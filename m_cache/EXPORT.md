# `export_embedded_m_cache.py`

Generates a paste-in block of the `m_cache` (or `m`) utilities. The functions in the block need no import and no `request_ws_update()`.

Run it on your computer with Python 3, not inside the game.

## Which functions depend on the world size

| Functions | World size | `-w` | Header tag |
| --- | --- | --- | --- |
| `bounded_move_x`, `bounded_move_y`, `bounded_move_to` | Any size | Not needed | `[any size]` |
| Everything else | Only the size you export | Required | The size, such as `[32]` |

One block can hold both kinds. The header tags each function, so you can see what stops working after `set_world_size()`.

## Quick start

```bash
python export_embedded_m_cache.py -w 32 -f move_to:input=tuple:return=true -f get_distance
```

This writes `m_embed_32.py` next to the exporter and prints its path. A block with only bounded moves is named `m_embed_any.py`:

```bash
python export_embedded_m_cache.py -f bounded_move_to:input=tuple:return=true
```

Then:

1. Paste the block at the **top level** of your game script, above the code that uses it.
2. Delete the exported names from your `m_cache` / `m` import. If you then import nothing else from it, delete the import and `request_ws_update()` too.

## Options

| Option | Meaning | Default |
| --- | --- | --- |
| `-w`, `--world-size` | Farm size, 3 to 32 | required, except for bounded moves only |
| `-f`, `--features` | One feature and its settings; repeat for more | required |
| `-b`, `--backend` | `m_cache` (lookup tables) or `m` (arithmetic, no tables) | `m_cache` |
| `--out` | Output path (overwrites) | `m_embed_<size>.py` or `m_embed_any.py` |
| `--stdout` | Print the block and write no file | off |
| `--list-features` | List the features, their settings and helpers | |

Exit code `0` is success. `2` means bad input, with the reason on stderr.

## Feature settings

```
-f NAME[:input=xy|tuple][:return=true|false]
```

`-f move_to,get_distance` also works, and settings stay with their own name. `input` defaults to `xy`, and `return` to `false` for movement features.

| Feature | `input` | `return` | Helpers |
| --- | --- | --- | --- |
| `move_x`, `move_y` | `xy`, `tuple` | `false`, `true` (that axis's target) | none |
| `move_to` | `xy`, `tuple` | `false`, `true` (the destination; tuple input only) | `move_x`, `move_y` |
| `bounded_move_x`, `bounded_move_y` (no wrapping) | `xy`, `tuple` | `false`, `true` (that axis's target) | none |
| `bounded_move_to` (no wrapping) | `xy`, `tuple` | `false`, `true` (the destination; tuple input only) | `bounded_move_x`, `bounded_move_y` |
| `get_distance` | `xy`, `tuple` | always the distance | `get_axis_distance` |
| `get_coordinate_by_offset` | `xy`, `tuple` | always `(x, y)` | both single-axis offsets |
| `get_axis_distance` | `xy` | always the distance | none |
| `get_x_axis_by_offset`, `get_y_axis_by_offset` | `xy` | always the coordinate | none |

The other features always return their value: `return=true` is accepted, `return=false` is an error.

The header of each block lists every generated function with its size tag, what it returns, whether it wraps around the edges and which arguments are tuples.

### Returns

`return=true` on a movement feature hands back a value the function already has, so it adds 0 ticks. `move_to` and `bounded_move_to` need `input=tuple` for it, because building a pair from `xy` input would cost 1 tick. Asking for it with `xy` input stops the export and prints how to switch. `get_coordinate_by_offset` always creates a new `(x, y)` pair, so its cost includes that 1 tick.

### Tuple input

```python
move_to(destination, from_tile)
move_x(destination, from_tile)             # moves along x only
move_y(destination, from_tile)             # moves along y only
bounded_move_x(destination, from_tile)     # no wrapping, x only
bounded_move_y(destination, from_tile)     # no wrapping, y only
bounded_move_to(destination, from_tile)
get_distance(tile2, tile1)
get_coordinate_by_offset(offset, from_tile)
```

```python
# exported with -f move_to:input=tuple:return=true
here = (get_pos_x(), get_pos_y())
here = move_to((5, 3), here)
```

- **No default position.** `from_tile` is required, so you track the position yourself. A wrong `from_tile` sends the drone to the wrong place.
- **Building a tuple costs 1 tick.** Passing two new tuples adds 2 ticks to a call. Reuse tuples you already have, such as a returned destination or a stored list of targets.

## Helpers

- A helper you **don't** request is built into the feature that needs it.
- A helper you **do** request is generated with its own settings, and the feature calls it. The call adds no ticks.
- One exception: an `xy` `move_to` or `bounded_move_to` doesn't call a tuple helper, because it would have to build two tuples. It builds those steps in.

## Custom operations

The export has no per-step operation. If your script uses an `enable_*` operation, keep importing `m_cache` or `m`.

## Rules for the pasted block

- **Mind the size tags.** A function tagged `[32]` takes wrong routes or gives wrong results on another size. Re-export after a size change. `[any size]` functions need nothing.
- **Keep it at top level.** A `def` inside `if`, `for` or `while` costs 1 extra tick per call.
- **One block per script.** Two blocks reuse the same function names.
- **Paste the block rather than importing it.** `from m_embed_32 import *` makes `get_time()`, `get_tick_count()` and `quick_print()` cost 1 tick per call.

## Measured cost

Size 32, `move_to` and `get_distance`, in the [TFWR_Simulator](https://github.com/MengLeiFudge/TFWR_Simulator) headless C# simulator (game build `26732695`). Not measured in the live game.

| Version | Setup | `move_to` | `get_distance` |
| --- | ---: | ---: | ---: |
| `from m_cache import *` | 97 | 407 | 6 |
| `from m_cache import` names | 97 | 406 | 5 |
| Exported, helpers built in | 38 | 406 | 5 |
| Exported, helpers requested | 41 | 406 | 5 |
| Exported, tuple input, stored tuples | 38 | 406 | 5 |

Setup includes the import. `move_to` includes 400 ticks for its two moves. The `*` row is 1 tick higher per call because the measurement itself uses `get_tick_count()`.
