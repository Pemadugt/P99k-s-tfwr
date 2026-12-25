# `export_embedded_m_cache.py`

Generates a paste-in block of the `m_cache` (or `m`) utilities for **one world size**. A script using the block needs no import and no `request_ws_update()`.

Run it on your computer with Python 3, not inside the game.

## Quick start

```bash
python export_embedded_m_cache.py -w 32 -f move_to:input=tuple:return=true -f get_distance
```

This writes `m_embed_32.py` next to the exporter and prints its path. Then:

1. Paste the block at the **top level** of your game script, above the code that uses it.
2. Delete the `m_cache` / `m` import and any `request_ws_update()` call.

## Options

| Option | Meaning | Default |
| --- | --- | --- |
| `-w`, `--world-size` | Farm size, 3 to 32 | required |
| `-f`, `--features` | One feature and its settings; repeat for more | required |
| `-b`, `--backend` | `m_cache` (lookup tables) or `m` (arithmetic, no tables) | `m_cache` |
| `--out` | Output path (overwrites) | `m_embed_<size>.py` |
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

The header of each block lists the generated signatures and what they return.

### Returns

`return=true` on a movement feature hands back a value the function already has, so it adds 0 ticks. `move_to` and `bounded_move_to` need `input=tuple` for it, because building a pair from `xy` input would cost 1 tick. Asking for it with `xy` input stops the export and prints how to switch. `get_coordinate_by_offset` must build its result, so it pays that tick.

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

- **One size only.** Re-export after a world size change. A wrong size gives wrong routes.
- **Keep it at top level.** A `def` inside `if`, `for` or `while` costs 1 extra tick per call.
- **One block per script.** Two blocks reuse the same function names.
- **Don't switch to `from m_embed_32 import *`.** A wildcard import makes built-in calls such as `move()` cost 1 extra tick.

## Measured cost

Size 32, `move_to` and `get_distance`, in the [TFWR_Simulator](https://github.com/MengLeiFudge/TFWR_Simulator) headless C# simulator (game build `26732695`). Not measured in the live game.

| Version | Setup | `move_to` | `get_distance` |
| --- | ---: | ---: | ---: |
| `from m_cache import *` | 164 | 407 | 6 |
| `from m_cache import` names | 164 | 406 | 5 |
| Exported, helpers built in | 38 | 406 | 5 |
| Exported, helpers requested | 41 | 406 | 5 |
| Exported, tuple input, stored tuples | 38 | 406 | 5 |

Setup includes the import. `move_to` includes 400 ticks for its two moves.
