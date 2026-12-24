#!/usr/bin/env python3
"""Export a paste-in version of the m_cache / m movement utilities.

Runs on your PC with normal Python 3 (NOT inside the game).
The output is a code block for one world size: paste it at the top of a game
script, then remove `from m_cache import ...` and request_ws_update().

Examples:
    python export_embedded_m_cache.py --world-size 32 --features move_to
    python export_embedded_m_cache.py -w 32 -f move_to,get_distance --inline-helpers
    python export_embedded_m_cache.py -w 8 -f move_to --input tuple --inline-helpers
    python export_embedded_m_cache.py -w 6 -f move_to -o "harvest()" --stdout

See EXPORT.md for the full guide.
"""
import argparse
import ast
import re
import sys
import textwrap
from pathlib import Path

# feature -> helpers it calls when --inline-helpers is off
FEATURES = {
    "move_x": (),
    "move_y": (),
    "move_to": ("move_x", "move_y"),
    "bounded_move_to": (),
    "get_axis_distance": (),
    "get_distance": ("get_axis_distance",),
    "get_x_axis_by_offset": (),
    "get_y_axis_by_offset": (),
    "get_coordinate_by_offset": ("get_x_axis_by_offset", "get_y_axis_by_offset"),
}
MOVERS = ("move_x", "move_y", "move_to", "bounded_move_to")
# Features that take coordinate pairs when --input tuple is used
TUPLE_FEATURES = ("move_to", "bounded_move_to", "get_distance", "get_coordinate_by_offset")

FROM_X = "from_x=get_pos_x()"
FROM_Y = "from_y=get_pos_y()"


def indent(lines, depth=1):
    return ["\t" * depth + line for line in lines]


def parse_operation(text):
    """Return (global_lines, body_lines) for the per-step operation."""
    text = textwrap.dedent(text).strip("\n")
    if not text.strip():
        return [], []
    try:
        tree = ast.parse(text)
    except SyntaxError as error:
        raise ValueError("operation is not valid code: %s" % error)

    def check(node, in_loop):
        if isinstance(node, (ast.Return, ast.FunctionDef, ast.Lambda, ast.ClassDef)):
            raise ValueError("operation cannot use return, def, lambda or class")
        if isinstance(node, (ast.Break, ast.Continue)) and not in_loop:
            raise ValueError("operation cannot break/continue outside its own loop")
        in_loop = in_loop or isinstance(node, (ast.For, ast.While))
        for child in ast.iter_child_nodes(node):
            check(child, in_loop)

    check(tree, False)

    global_lines, body = [], []
    for line in text.splitlines():
        if not line.strip():
            continue
        names = re.match(r"\s*global\s+(.+?)\s*(#.*)?$", line)
        if names:
            # The game accepts one name per global statement
            for name in names.group(1).split(","):
                new = "global " + name.strip()
                if new not in global_lines:
                    global_lines.append(new)
            continue
        spaces = len(line) - len(line.lstrip(" "))
        body.append("\t" * (spaces // 4) + line.lstrip(" "))
    if global_lines:
        # A block that only held `global` lines would now be empty
        try:
            ast.parse("\n".join(body))
        except SyntaxError:
            raise ValueError("put global statements at the top of the operation")
    return global_lines, body


class Builder:
    def __init__(self, ws, backend, input_mode, inline, operation):
        self.ws = ws
        self.half = ws // 2
        self.backend = backend
        self.tuple_mode = input_mode == "tuple"
        self.inline = inline
        self.op_globals, self.op_body = operation
        self.policy = "world%d_policy" % ws
        self.dist = "world%d_dist" % ws

    # ---------------- movement ----------------
    def step(self, direction):
        return ["move(%s)" % direction] + self.op_body

    def loop(self, head, direction):
        return [head] + indent(self.step(direction))

    def axis_move(self, axis, to, frm):
        positive, negative = ("East", "West") if axis == "x" else ("North", "South")
        if self.backend == "m_cache":
            names = "d,_" if axis == "x" else "_,d"
            head = "for %s in %s[%s - %s]:" % (names, self.policy, to, frm)
            return self.loop(head, "d")
        delta = "delta_" + axis
        return (
            ["%s = (%s - %s) %% %d" % (delta, to, frm, self.ws),
             "if %s <= %d:" % (delta, self.half)]
            + indent(self.loop("for _ in range(%s):" % delta, positive))
            + ["else:"]
            + indent(self.loop("for _ in range(%d, %s, -1):" % (self.ws, delta), negative))
        )

    def bounded(self):
        lines = []
        for head, direction in (
            ("for _ in range(from_x, to_x):", "East"),
            ("for _ in range(to_x, from_x):", "West"),
            ("for _ in range(from_y, to_y):", "North"),
            ("for _ in range(to_y, from_y):", "South"),
        ):
            lines += self.loop(head, direction)
        return lines

    # ---------------- distance ----------------
    def axis_distance(self, result, a, b):
        """Statements that set `result` to the wrapped distance (m backend)."""
        delta = "delta_" + result
        return [
            "%s = (%s - %s) %% %d" % (delta, a, b, self.ws),
            "if %s < %d:" % (delta, self.half),
            "\t%s = %s" % (result, delta),
            "else:",
            "\t%s = %d - %s" % (result, self.ws, delta),
        ]

    # ---------------- functions ----------------
    def function(self, name):
        ws = self.ws
        tuple_in = self.tuple_mode and name in TUPLE_FEATURES
        head, body = None, []

        if name in ("move_x", "move_y"):
            axis = name[-1]
            head = "def %s(to_%s, from_%s=get_pos_%s()):" % (name, axis, axis, axis)
            body = self.axis_move(axis, "to_" + axis, "from_" + axis)

        elif name in ("move_to", "bounded_move_to"):
            if tuple_in:
                head = "def %s(destination, from_tile):" % name
                body = ["to_x, to_y = destination", "from_x, from_y = from_tile"]
            else:
                head = "def %s(to_x, to_y, %s, %s):" % (name, FROM_X, FROM_Y)
            if name == "bounded_move_to":
                body += self.bounded()
            elif self.inline:
                body += self.axis_move("x", "to_x", "from_x")
                body += self.axis_move("y", "to_y", "from_y")
            else:
                body += ["move_x(to_x, from_x)", "move_y(to_y, from_y)"]
            if tuple_in:
                body.append("return destination")

        elif name == "get_axis_distance":
            head = "def get_axis_distance(from_a, to_b):"
            if self.backend == "m_cache":
                body = ["return %s[to_b - from_a]" % self.dist]
            else:
                body = self.axis_distance("steps", "from_a", "to_b") + ["return steps"]

        elif name == "get_distance":
            if tuple_in:
                head = "def get_distance(tile2, tile1):"
                body = ["x_tile2, y_tile2 = tile2", "x_tile1, y_tile1 = tile1"]
            else:
                head = ("def get_distance(x_tile2, y_tile2, "
                        "x_tile1=get_pos_x(), y_tile1=get_pos_y()):")
            if not self.inline:
                body += ["return get_axis_distance(x_tile1, x_tile2) "
                         "+ get_axis_distance(y_tile1, y_tile2)"]
            elif self.backend == "m_cache":
                body += ["return %s[x_tile2 - x_tile1] + %s[y_tile2 - y_tile1]"
                         % (self.dist, self.dist)]
            else:
                body += self.axis_distance("x_steps", "x_tile1", "x_tile2")
                body += self.axis_distance("y_steps", "y_tile1", "y_tile2")
                body += ["return x_steps + y_steps"]

        elif name in ("get_x_axis_by_offset", "get_y_axis_by_offset"):
            axis = name[4]
            head = "def %s(offset, from_%s=get_pos_%s()):" % (name, axis, axis)
            body = ["return (from_%s + offset) %% %d" % (axis, ws)]

        elif name == "get_coordinate_by_offset":
            if tuple_in:
                head = "def get_coordinate_by_offset(offset, from_tile):"
                body = ["offset_x, offset_y = offset", "from_x, from_y = from_tile"]
            else:
                head = ("def get_coordinate_by_offset(offset_x, offset_y, %s, %s):"
                        % (FROM_X, FROM_Y))
            if self.inline:
                body += ["return (from_x + offset_x) %% %d, (from_y + offset_y) %% %d"
                         % (ws, ws)]
            else:
                body += ["return get_x_axis_by_offset(offset_x, from_x), "
                         "get_y_axis_by_offset(offset_y, from_y)"]

        if any("move(" in line for line in body):
            body = self.op_globals + body
        return [head] + indent(body)

    # ---------------- tables ----------------
    def move_table(self):
        """Return (lines, setup_ticks). Index = target - current."""
        east, west = "_w%d_en" % self.ws, "_w%d_ws" % self.ws
        lines = ["%s = (East, North)" % east, "%s = (West, South)" % west,
                 "%s = (" % self.policy]
        for d in range(self.ws):
            pair, count = (east, d) if d <= self.half else (west, self.ws - d)
            inner = ", ".join([pair] * count) + ("," if count == 1 else "")
            lines.append("\t(%s)," % inner)
        lines.append(")")
        # 2 pairs + one tuple per entry + the outer tuple
        return lines, self.ws + 3

    def dist_table(self):
        values = [str(min(d, self.ws - d)) for d in range(self.ws)]
        return ["%s = (%s)" % (self.dist, ", ".join(values))], 1


def build(ws, features, backend="m_cache", input_mode="xy", inline=False,
          operation="", command=""):
    if not 3 <= ws <= 32:
        raise ValueError("world size must be 3 to 32")
    unknown = [f for f in features if f not in FEATURES]
    if unknown or not features:
        raise ValueError("unknown or empty features: %s (choose from %s)"
                         % (",".join(unknown), ",".join(FEATURES)))
    operation = parse_operation(operation)
    if (operation[0] or operation[1]) and not any(f in MOVERS for f in features):
        raise ValueError("an operation needs at least one movement feature")

    wanted = set(features)
    if not inline:
        for feature in features:
            wanted.update(FEATURES[feature])
    # FEATURES order puts helpers before the functions that call them
    ordered = [f for f in FEATURES if f in wanted]

    builder = Builder(ws, backend, input_mode, inline, operation)
    functions = []
    for name in ordered:
        functions += builder.function(name) + [""]
    used = "\n".join(functions)

    tables, table_ticks = [], 0
    for marker, make in ((builder.policy, builder.move_table),
                         (builder.dist, builder.dist_table)):
        if marker + "[" in used:
            lines, ticks = make()
            tables += lines + [""]
            table_ticks += ticks

    header = [
        "# " + "=" * 68,
        "# Embedded %s utilities (generated, do not edit by hand)" % backend,
        "# World size: %d ONLY. Re-export if the size changes." % ws,
        "# Features: %s" % ", ".join(ordered),
        "# Input: %s | helpers inlined: %s | per-step operation: %s"
        % (input_mode, "yes" if inline else "no", "yes" if operation[1] else "no"),
        "# Setup cost (estimated): %d ticks (%d tables + %d def)"
        % (table_ticks + len(ordered), table_ticks, len(ordered)),
        "# Paste at the TOP LEVEL of your script (not inside if/for/while).",
        "# Then remove the m_cache/m import and request_ws_update().",
    ]
    if input_mode == "tuple":
        header += [
            "# Tuple input: %s" % ", ".join(f for f in ordered if f in TUPLE_FEATURES),
            "#   both arguments are REQUIRED (no default position).",
        ]
    if command:
        header.append("# Command: " + command)
    header += ["# " + "=" * 68, ""]
    return "\n".join(header + tables + functions).rstrip() + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("-w", "--world-size", type=int, help="3 to 32")
    parser.add_argument("-f", "--features", help="comma separated, see --list-features")
    parser.add_argument("-b", "--backend", choices=("m_cache", "m"), default="m_cache")
    parser.add_argument("-i", "--input", choices=("xy", "tuple"), default="xy",
                        dest="input_mode")
    parser.add_argument("--inline-helpers", action="store_true",
                        help="merge helper functions into the features that use them")
    parser.add_argument("-o", "--operation", action="append", default=[],
                        help="code run after every move; repeat for more lines")
    parser.add_argument("--operation-file", help="read the operation from a file")
    parser.add_argument("--out", help="output file (default: next to this script)")
    parser.add_argument("--stdout", action="store_true", help="print, write no file")
    parser.add_argument("--list-features", action="store_true")
    args = parser.parse_args(argv)

    if args.list_features:
        for name, helpers in FEATURES.items():
            print(name + (" (helpers: %s)" % ", ".join(helpers) if helpers else ""))
        return 0
    if args.world_size is None or not args.features:
        parser.error("--world-size and --features are required")
    if args.operation and args.operation_file:
        parser.error("use --operation or --operation-file, not both")

    try:
        operation = "\n".join(args.operation)
        if args.operation_file:
            operation = Path(args.operation_file).read_text(encoding="utf-8-sig")
        features = [f.strip() for f in args.features.split(",") if f.strip()]
        command = "export_embedded_m_cache.py -w %d -f %s -b %s -i %s%s%s" % (
            args.world_size, ",".join(features), args.backend, args.input_mode,
            " --inline-helpers" if args.inline_helpers else "",
            " (+ operation)" if operation.strip() else "")
        code = build(args.world_size, features, args.backend, args.input_mode,
                     args.inline_helpers, operation, command)
    except (ValueError, OSError) as error:
        print("error: %s" % error, file=sys.stderr)
        return 2

    if args.stdout:
        sys.stdout.write(code)
        return 0
    name = "m_embed_%d.py" % args.world_size
    path = Path(args.out) if args.out else Path(__file__).resolve().parent / name
    path.write_text(code, encoding="utf-8", newline="\n")
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
