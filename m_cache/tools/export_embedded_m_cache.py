#!/usr/bin/env python3
"""Export a paste-in version of the m_cache / m movement utilities.

Runs on your PC with normal Python 3 (NOT inside the game).
The output is a code block to paste at the top of a game script. The exported
names then come from the block, so remove them from your m_cache/m import.

The bounded_* moves work on every world size and don't need -w. Every other
function is built for the size given with -w. Give several sizes (-w 8,16,32)
and the block gets its own request_ws_update() to switch between them.

Each feature is one -f NAME[:input=xy|tuple][:return=true|false].
Repeat -f (or separate features with commas).

Examples:
    python export_embedded_m_cache.py -w 32 -f move_to
    python export_embedded_m_cache.py -w 32 -f move_to:input=tuple:return=true -f get_distance
    python export_embedded_m_cache.py -w 8 -f move_x:return=true -f move_to:return=false --stdout
    python export_embedded_m_cache.py -f bounded_move_to          (any size)
    python export_embedded_m_cache.py -w 8,16,32 -f move_to       (switchable)

A helper you request with -f is generated as its own function and reused.
A helper you don't request is built into the feature that needs it.

See ../docs/EXPORT.md for the full guide.
"""
import argparse
import re
import sys
import textwrap
from pathlib import Path

XY = ("xy",)
XY_OR_TUPLE = ("xy", "tuple")

# False/True: a movement function returns nothing unless return=true.
OPTIONAL = ("false", "true")

# feature -> (input modes, return modes, helpers). The first mode is the default.
# No return modes means the function always returns its computed value.
FEATURES = {
    "move_x": (XY_OR_TUPLE, OPTIONAL, ()),
    "move_y": (XY_OR_TUPLE, OPTIONAL, ()),
    "move_to": (XY_OR_TUPLE, OPTIONAL, ("move_x", "move_y")),
    "bounded_move_x": (XY_OR_TUPLE, OPTIONAL, ()),
    "bounded_move_y": (XY_OR_TUPLE, OPTIONAL, ()),
    "bounded_move_to": (XY_OR_TUPLE, OPTIONAL, ("bounded_move_x", "bounded_move_y")),
    "get_axis_distance": (XY, (), ()),
    "get_distance": (XY_OR_TUPLE, (), ("get_axis_distance",)),
    "get_x_axis_by_offset": (XY, (), ()),
    "get_y_axis_by_offset": (XY, (), ()),
    "get_coordinate_by_offset": (
        XY_OR_TUPLE, (), ("get_x_axis_by_offset", "get_y_axis_by_offset")),
}

# These read no world size, so their code is the same for every size.
SIZE_FREE = ("bounded_move_x", "bounded_move_y", "bounded_move_to")

FROM_X = "from_x=get_pos_x()"
FROM_Y = "from_y=get_pos_y()"


TUPLE_GUIDE = """%(name)s: return=true needs tuple input.
With xy input, building the (x, y) pair to return would cost 1 tick.
Switch to tuple mode:
    -f %(name)s:input=tuple:return=true
Then pass tuples and keep the returned position:
    here = (get_pos_x(), get_pos_y())
    here = %(name)s((5, 3), here)
from_tile has no default, so always pass your current position."""


def indent(lines, depth=1):
    return ["\t" * depth + line for line in lines]


def parse_feature(text):
    """Parse NAME[:input=..][:return=..] into (name, input, return)."""
    name, *settings = [part.strip() for part in text.split(":")]
    if name not in FEATURES:
        raise ValueError("unknown feature: %s (choose from %s)"
                         % (name, ", ".join(FEATURES)))
    inputs, returns, _ = FEATURES[name]
    chosen = {}
    for setting in settings:
        key, _, value = setting.partition("=")
        if key not in ("input", "return") or key in chosen:
            raise ValueError("%s: bad or repeated setting: %s" % (name, setting))
        chosen[key] = value

    input_mode = chosen.get("input", inputs[0])
    if input_mode not in inputs:
        raise ValueError("%s: input must be %s" % (name, " or ".join(inputs)))
    return_mode = chosen.get("return")
    if return_mode not in (None,) + OPTIONAL:
        raise ValueError("%s: return must be true or false" % name)
    if not returns:
        if return_mode == "false":
            raise ValueError("%s: always returns its value, remove return=false"
                             % name)
        return name, input_mode, None
    return_mode = return_mode or returns[0]
    if (name in ("move_to", "bounded_move_to")
            and return_mode == "true" and input_mode != "tuple"):
        raise ValueError(TUPLE_GUIDE % {"name": name})
    return name, input_mode, return_mode


def parse_features(texts):
    """Return {name: (input, return)} from a list of -f values."""
    specs = {}
    for text in texts:
        for item in text.split(","):
            if not item.strip():
                continue
            name, input_mode, return_mode = parse_feature(item.strip())
            if name in specs:
                raise ValueError("%s is listed twice" % name)
            specs[name] = (input_mode, return_mode)
    if not specs:
        raise ValueError("no features given")
    return specs


def size_list(ws):
    """None, a size, "8,16" or a list of those -> sorted sizes, no repeats."""
    values = [] if ws is None else ws if isinstance(ws, (list, tuple)) else [ws]
    sizes = set()
    for value in values:
        for item in str(value).split(","):
            if not item.strip():
                continue
            if not item.strip().isdigit() or not 3 <= int(item) <= 32:
                raise ValueError("world size must be 3 to 32, not %s" % item)
            sizes.add(int(item))
    return sorted(sizes)


def repeated(name, count):
    """Source for a tuple holding `name` `count` times."""
    return "(" + ", ".join([name] * count) + ("," if count == 1 else "") + ")"


def distances(size):
    return "(%s)" % ", ".join(str(min(d, size - d)) for d in range(size))


class Builder:
    def __init__(self, size, backend, specs):
        """`size` is the one world size, or None to read it from globals."""
        self.size = size
        self.backend = backend
        self.specs = specs
        if size is None:
            self.ws, self.half = "_ws", "_half"
            self.policy, self.dist = "_policy", "_dist"
        else:
            self.ws, self.half = str(size), str(size // 2)
            self.policy = "world%d_policy" % size
            self.dist = "world%d_dist" % size

    # ---------------- movement ----------------
    def loop(self, head, direction):
        return [head, "\tmove(%s)" % direction]

    def axis_move(self, axis, to, frm):
        positive, negative = ("East", "West") if axis == "x" else ("North", "South")
        if self.backend == "m_cache":
            names = "d,_" if axis == "x" else "_,d"
            head = "for %s in %s[%s - %s]:" % (names, self.policy, to, frm)
            return self.loop(head, "d")
        delta = "delta_" + axis
        return (
            ["%s = (%s - %s) %% %s" % (delta, to, frm, self.ws),
             "if %s <= %s:" % (delta, self.half)]
            + indent(self.loop("for _ in range(%s):" % delta, positive))
            + ["else:"]
            + indent(self.loop("for _ in range(%s, %s, -1):" % (self.ws, delta), negative))
        )

    def bounded_axis(self, axis):
        positive, negative = ("East", "West") if axis == "x" else ("North", "South")
        to, frm = "to_" + axis, "from_" + axis
        return (self.loop("for _ in range(%s, %s):" % (frm, to), positive)
                + self.loop("for _ in range(%s, %s):" % (to, frm), negative))

    def move_to_parts(self, name, input_mode):
        """Body of a 2D move: call a requested helper, else build it in."""
        lines, needs = [], set()
        for axis in ("x", "y"):
            helper = name[:-len("to")] + axis
            helper_input = self.specs.get(helper, (None, None))[0]
            if helper_input == "tuple" and input_mode == "tuple":
                lines.append("%s(destination, from_tile)" % helper)
                continue
            needs.add(axis)
            if helper_input == "xy":
                lines.append("%s(to_%s, from_%s)" % (helper, axis, axis))
            elif name == "bounded_move_to":
                lines += self.bounded_axis(axis)
            else:
                # Not requested, or a tuple helper that xy input can't feed
                # without building two tuples (2 ticks): build it in.
                lines += self.axis_move(axis, "to_" + axis, "from_" + axis)
        return lines, needs

    # ---------------- distance ----------------
    def axis_distance(self, result, a, b):
        """Statements that set `result` to the wrapped distance (m backend)."""
        delta = "delta_" + result
        return [
            "%s = (%s - %s) %% %s" % (delta, a, b, self.ws),
            "if %s <= %s:" % (delta, self.half),
            "\t%s = %s" % (result, delta),
            "else:",
            "\t%s = %s - %s" % (result, self.ws, delta),
        ]

    # ---------------- functions ----------------
    def function(self, name):
        """Return the lines of one function."""
        ws = self.ws
        input_mode, return_mode = self.specs[name]
        tuple_in = input_mode == "tuple"
        head, body = None, []

        if name in ("move_x", "move_y", "bounded_move_x", "bounded_move_y"):
            axis = name[-1]
            if tuple_in:
                head = "def %s(destination, from_tile):" % name
                names = "%s, _" if axis == "x" else "_, %s"
                body = ["%s = destination" % (names % ("to_" + axis)),
                        "%s = from_tile" % (names % ("from_" + axis))]
            else:
                head = "def %s(to_%s, from_%s=get_pos_%s()):" % (name, axis, axis, axis)
            if name.startswith("bounded"):
                body += self.bounded_axis(axis)
            else:
                body += self.axis_move(axis, "to_" + axis, "from_" + axis)
            if return_mode == "true":
                body.append("return to_" + axis)

        elif name in ("move_to", "bounded_move_to"):
            moves, needs = self.move_to_parts(name, input_mode)
            if tuple_in:
                head = "def %s(destination, from_tile):" % name
                # Unpack only the axes this body reads itself
                for prefix, pair in (("to", "destination"), ("from", "from_tile")):
                    if needs:
                        names = [prefix + "_" + a if a in needs else "_"
                                 for a in ("x", "y")]
                        body.append("%s, %s = %s" % (names[0], names[1], pair))
            else:
                head = "def %s(to_x, to_y, %s, %s):" % (name, FROM_X, FROM_Y)
            body += moves
            if return_mode == "true":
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
            if "get_axis_distance" in self.specs:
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
            body = ["return (from_%s + offset) %% %s" % (axis, ws)]

        elif name == "get_coordinate_by_offset":
            if tuple_in:
                head = "def get_coordinate_by_offset(offset, from_tile):"
                body = ["offset_x, offset_y = offset", "from_x, from_y = from_tile"]
            else:
                head = ("def get_coordinate_by_offset(offset_x, offset_y, %s, %s):"
                        % (FROM_X, FROM_Y))
            values = []
            for axis in ("x", "y"):
                helper = "get_%s_axis_by_offset" % axis
                if helper in self.specs:
                    values.append("%s(offset_%s, from_%s)" % (helper, axis, axis))
                else:
                    values.append("(from_%s + offset_%s) %% %s" % (axis, axis, ws))
            body += ["return " + ", ".join(values)]

        return [head] + indent(body)

    def returns(self, name):
        """What the function hands back, for the header comment."""
        return_mode = self.specs[name][1]
        if return_mode == "false":
            return "None"
        if return_mode == "true":
            return "destination" if name.endswith("_to") else "to_" + name[-1]
        if name.endswith("distance"):
            return "distance"
        if name == "get_coordinate_by_offset":
            return "(x, y)"
        return "coordinate"

    # ---------------- tables ----------------
    def move_table(self):
        """Return (lines, setup_ticks). Index = target - current."""
        east, west = "_w%d_en" % self.size, "_w%d_ws" % self.size
        lines = ["%s = (East, North)" % east, "%s = (West, South)" % west,
                 "%s = (" % self.policy]
        for d in range(self.size):
            far = d > self.size // 2
            pair, count = (west, self.size - d) if far else (east, d)
            lines.append("\t%s," % repeated(pair, count))
        lines.append(")")
        # 2 pairs + one tuple per entry + the outer tuple
        return lines, self.size + 3

    def dist_table(self):
        return ["%s = %s" % (self.dist, distances(self.size))], 1


def shared_tables(sizes, moves, dists):
    """Tables for several sizes. Return (lines, setup_ticks)."""
    lines, ticks = [], 0
    if moves:
        lines = ["# _neN: N steps of (East, North). _swN: N steps of (West, South).",
                 "_ne = (East, North)", "_sw = (West, South)"]
        longest_ne = max(size // 2 for size in sizes)
        longest_sw = max((size - 1) // 2 for size in sizes)
        lines += ["_ne%d = %s" % (n, repeated("_ne", n))
                  for n in range(longest_ne + 1)]
        lines += ["_sw%d = %s" % (n, repeated("_sw", n))
                  for n in range(1, longest_sw + 1)]
        ticks = len(lines) - 1  # every line but the comment builds a tuple
    lines.append("# world size: " + ("(delta_moves, distances)" if moves and dists
                                    else "delta_moves" if moves else "distances"))
    lines.append("_tables = {")
    for size in sizes:
        parts = []
        if moves:
            parts.append("(%s)" % ", ".join(
                "_ne%d" % d if d <= size // 2 else "_sw%d" % (size - d)
                for d in range(size)))
        if dists:
            parts.append(distances(size))
        value = parts[0] if len(parts) == 1 else "(%s, %s)" % tuple(parts)
        lines.append("\t%d: %s," % (size, value))
        ticks += len(parts) + (len(parts) == 2)
    lines.append("}")
    # The dictionary costs 1 tick, plus 1 per entry
    return lines, ticks + 1 + len(sizes)


def requester(moves, dists, needs_ws, needs_half):
    """The block's own request_ws_update(). Return (lines, what it returns)."""
    names = [name for name, used in (("_ws", needs_ws), ("_half", needs_half),
                                     ("_policy", moves), ("_dist", dists)) if used]
    body = ["global " + name for name in names]
    if needs_ws:
        body.append("_ws = new_ws")
    if needs_half:
        body.append("_half = new_ws // 2")
    if moves and dists:
        body += ["world_policy = _tables[new_ws]",
                 "_policy, _dist = world_policy",
                 "return world_policy"]
        returns = "(delta_moves, distances)"
    elif moves or dists:
        name = "_policy" if moves else "_dist"
        body += ["%s = _tables[new_ws]" % name, "return " + name]
        returns = "delta_moves" if moves else "distances"
    elif needs_half:
        body.append("return _half")
        returns = "ws // 2"
    else:
        returns = "None"
    head = "def request_ws_update(new_ws=get_world_size()):"
    return [head] + indent(body), returns


def notes(name, input_mode):
    """What a signature alone doesn't say, for the header comment."""
    found = []
    if name.startswith("bounded"):
        found.append("never wraps around the edges")
    elif name.startswith("move"):
        found.append("shortest way, wraps around the edges")
    elif name.endswith("distance"):
        found.append("shortest wrapped distance")
    else:
        found.append("result wraps around the edges")
    if input_mode == "tuple":
        pairs = {"get_distance": "tile2, tile1",
                 "get_coordinate_by_offset": "offset, from_tile"}
        found.append("%s: (x, y) tuples, no default"
                     % pairs.get(name, "destination, from_tile"))
    return found


def wrapped(text, first="# ", rest="#   "):
    """One long header sentence as comment lines."""
    return textwrap.wrap(text, width=72, initial_indent=first,
                         subsequent_indent=rest, break_on_hyphens=False)


def command_for(sizes, specs, backend):
    """The shortest command that reproduces this export."""
    # A size-free block has no tables, so neither -w nor -b changes it
    if not sizes:
        parts = ["export_embedded_m_cache.py"]
    else:
        parts = ["export_embedded_m_cache.py -w %s -b %s"
                 % (",".join(map(str, sizes)), backend)]
    for name, (input_mode, return_mode) in specs.items():
        text = name
        if input_mode != "xy":
            text += ":input=" + input_mode
        if return_mode == "true":
            text += ":return=true"
        parts.append("-f " + text)
    return " ".join(parts)


def size_header(sizes, tag, has_tables, has_free):
    """The header lines that say where the block works."""
    if not sizes:
        return ["# World size: any. Nothing in this block depends on it."]
    if len(sizes) == 1:
        lines = ["# World size: %s ONLY for the functions marked [%s]." % (tag, tag),
                 "#   Re-export if the size changes."]
    else:
        if has_tables:
            lines = wrapped("World sizes: %s ONLY, for the functions marked [%s]."
                            % (", ".join(map(str, sizes)), tag))
        else:
            lines = ["# World size: 3 to 32, for the functions marked [3-32]."]
        lines += wrapped("Call request_ws_update() after every world size change. "
                         "The last line of the block calls it once for you.")
        if has_tables:
            lines += wrapped("The farm must be one of the listed sizes at that "
                             "point and at every later call, or it stops with "
                             "an error.")
    if has_free:
        lines.append("#   Functions marked [any size] work on every farm.")
    return lines


def removal_notes(names, multi, backend):
    """What to change in the user's own import lines."""
    lines = wrapped("Delete these names from your m_cache/m import: %s."
                    % ", ".join(names))
    if not multi:
        return lines + [
            "# If you then import nothing else from m_cache or m, delete the",
            "#   import and request_ws_update() too."]
    return lines + wrapped(
        "If you still use other names from the module, load it with `import %s` "
        "and call %s.request_ws_update() as well, so that it doesn't replace "
        "this block's function." % (backend, backend))


def build(ws, features, backend="m_cache"):
    """Return the code block. `features` is a list of -f values.

    `ws` is one size or several (a list, or "8,16,32"). It may be None when no
    requested function depends on the world size.
    """
    specs = parse_features(features)
    # FEATURES order puts helpers before the functions that call them
    ordered = [f for f in FEATURES if f in specs]
    locked = [f for f in ordered if f not in SIZE_FREE]
    sizes = size_list(ws)
    if not locked:
        sizes = []
    elif not sizes:
        raise ValueError("--world-size is required: %s depend%s on it"
                         % (", ".join(locked), "s" if len(locked) == 1 else ""))
    multi = len(sizes) > 1

    # A size-free block never writes the builder's size out, so any will do
    builder = Builder(None if multi else (sizes or [32])[0], backend, specs)
    built = {name: builder.function(name) for name in ordered}
    used = "\n".join(line for lines in built.values() for line in lines)

    def uses(word):
        return re.search(r"\b%s\b" % word, used) is not None

    moves, dists = uses(builder.policy), uses(builder.dist)
    tables, table_ticks = [], 0
    setup, last, returns = [], [], None
    if multi:
        if moves or dists:
            lines, table_ticks = shared_tables(sizes, moves, dists)
            tables = lines + [""]
        setup, returns = requester(moves, dists, uses("_ws"), uses("_half"))
        setup.append("")
        last = ["# Set up for the current world size", "request_ws_update()"]
    else:
        for wanted, make in ((moves, builder.move_table),
                             (dists, builder.dist_table)):
            if wanted:
                lines, ticks = make()
                tables += lines + [""]
                table_ticks += ticks

    tag = ",".join(map(str, sizes))
    if multi and not tables:
        tag = "3-32"
    signatures = []
    if multi:
        signatures += [
            "#   [%s] request_ws_update(new_ws=get_world_size()) -> %s"
            % (tag, returns),
            "#        call it again after every world size change"]
    functions = []
    for name in ordered:
        lines = built[name]
        functions += lines + [""]
        signatures.append("#   [%s] %s -> %s"
                          % ("any size" if name in SIZE_FREE else tag,
                             lines[0][4:-1], builder.returns(name)))
        for note in notes(name, specs[name][0]):
            signatures += wrapped(note, "#        ", "#          ")

    if sizes:
        title = "%s utilities" % backend
    else:
        title = "movement utilities"

    defs = len(ordered) + multi
    # The first call reads the world size, then looks a table up (or halves it)
    first_call = (1 + (tables != [] or uses("_half"))) if multi else 0
    total = table_ticks + defs + first_call
    parts = "%d tables + %d def" % (table_ticks, defs)
    if multi:
        parts += " + %d first call" % first_call

    names = (["request_ws_update"] if multi else []) + ordered
    header = [
        "# " + "=" * 68,
        "# Embedded %s (generated, do not edit by hand)" % title,
    ] + size_header(sizes, tag, bool(tables), len(locked) < len(ordered)) + [
        "# Functions:"] + signatures + [
        "# Setup cost (estimated): %d tick%s (%s)"
        % (total, "" if total == 1 else "s", parts),
        "# Paste at the TOP LEVEL of your script (not inside if/for/while).",
    ] + removal_notes(names, multi, backend) + [
        "# Command: " + command_for(sizes, {n: specs[n] for n in ordered}, backend),
        "# " + "=" * 68,
        "",
    ]
    return "\n".join(header + tables + setup + functions + last).rstrip() + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("-w", "--world-size", action="append",
                        help="3 to 32, or several such as 8,16,32; "
                             "not needed for bounded_* only")
    parser.add_argument("-f", "--features", action="append", default=[],
                        help="NAME[:input=..][:return=..]; repeat for each feature")
    parser.add_argument("-b", "--backend", choices=("m_cache", "m"), default="m_cache")
    parser.add_argument("--out", help="output file (default: next to this script)")
    parser.add_argument("--stdout", action="store_true", help="print, write no file")
    parser.add_argument("--list-features", action="store_true")
    args = parser.parse_args(argv)

    if args.list_features:
        for name, (inputs, returns, helpers) in FEATURES.items():
            print("%s  input=%s  return=%s%s%s" % (
                name, "|".join(inputs), "|".join(returns) or "true (always)",
                "  any size" if name in SIZE_FREE else "",
                "  helpers: " + ", ".join(helpers) if helpers else ""))
        return 0
    if not args.features:
        parser.error("--features is required")

    try:
        code = build(args.world_size, args.features, args.backend)
        if args.stdout:
            sys.stdout.write(code)
            return 0
        specs = parse_features(args.features)
        sizes = [] if set(specs) <= set(SIZE_FREE) else size_list(args.world_size)
        if not sizes:
            label = "any"
        elif len(sizes) > 1 and "\n_tables = {" not in code:
            label = "all"  # several sizes without tables works on every size
        else:
            label = "_".join(map(str, sizes))
        name = "m_embed_%s.py" % label
        path = Path(args.out) if args.out else Path(__file__).resolve().parent / name
        path.write_text(code, encoding="utf-8", newline="\n")
    except (ValueError, OSError) as error:
        print("error: %s" % error, file=sys.stderr)
        return 2
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
