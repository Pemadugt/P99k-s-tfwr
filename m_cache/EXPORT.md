# `export_embedded_m_cache.py`

Generates a paste-in block of the `m_cache` (or `m`) utilities for **one world size**. A script using the block needs no import and no `request_ws_update()`.

Run it on your computer with Python 3, not inside the game.

## Quick start

```bash
python export_embedded_m_cache.py -w 32 -f move_to,get_distance --inline-helpers
```

This writes `m_embed_32.py` next to the exporter and prints its path. Then:

1. Paste the block at the **top level** of your game script, above the code that uses it.
2. Delete the `m_cache` / `m` import and any `request_ws_update()` call.

## Options

| Option | Meaning | Default |
| --- | --- | --- |
| `-w`, `--world-size` | Farm size, 3 to 32 | required |
| `-f`, `--features` | Comma-separated function names | required |
| `-b`, `--backend` | `m_cache` (lookup tables) or `m` (arithmetic, no tables) | `m_cache` |
| `-i`, `--input` | `xy` (separate numbers) or `tuple` (coordinate pairs) | `xy` |
| `--inline-helpers` | Build helpers into the functions that use them | off |
| `-o`, `--operation` | One line of code to run after every move; repeat for more lines | none |
| `--operation-file` | Read that code from a file | none |
| `--out` | Output path (overwrites) | `m_embed_<size>.py` |
| `--stdout` | Print the block and write no file | off |
| `--list-features` | List the features and their helpers | |

## Features and helpers

| Feature | Helpers removed by `--inline-helpers` |
| --- | --- |
| `move_x`, `move_y` | none |
| `move_to` | `move_x`, `move_y` |
| `bounded_move_to` (no wrapping) | none |
| `get_axis_distance` | none |
| `get_distance` | `get_axis_distance` |
| `get_x_axis_by_offset`, `get_y_axis_by_offset` | none |
| `get_coordinate_by_offset` | both single-axis offsets |

Without `--inline-helpers`, helpers are added automatically. With it, a helper appears on its own only if you also list it in `--features`.

## Tuple input

`--input tuple` changes four functions. The others are unchanged.

```python
move_to(destination, from_tile)            # returns destination
bounded_move_to(destination, from_tile)    # returns destination
get_distance(tile2, tile1)
get_coordinate_by_offset(offset, from_tile)
```

```python
here = (get_pos_x(), get_pos_y())
here = move_to((5, 3), here)
```

**Trade-offs**

- **No default position.** `from_tile` is required, so you track the position yourself. A wrong `from_tile` sends the drone to the wrong place.
- **Building a tuple costs 1 tick.** Passing two new tuples made a `move_to` cost 408 ticks instead of 406. Reuse tuples you already have, such as the returned destination or a stored list of targets.

## Operation

```bash
python export_embedded_m_cache.py -w 6 -f move_to -o "if can_harvest():" -o "    harvest()"
```

- The code is written straight into each move loop. It runs on every tile you arrive on, including the target, but not the start.
- It is fixed at export time. There is no `enable_*()` switching.
- Indent with 4 spaces. `return`, `def` and `lambda` are rejected.
- Put `global name` lines first, one name per line.
- Don't assign to the function's own names (`to_x`, `from_x`, `d`, ...).
- This checks Python syntax only. Test operations in the game, whose language is smaller.

## Rules for the pasted block

- **One size only.** Re-export after a world size change. A wrong size gives wrong routes.
- **Keep it at top level.** A `def` inside `if`, `for` or `while` costs 1 extra tick per call.
- **One block per script.** Two blocks reuse the same function names.
- **Don't switch to `from m_embed_32 import *`.** A wildcard import makes built-in calls such as `move()` cost 1 extra tick.

## Measured cost

Size 32, `move_to` and `get_distance`, in the [TFWR_Simulator](https://github.com/MengLeiFudge/TFWR_Simulator) headless C# simulator (game build `26732695`). Not measured in the live game.

| Version | Setup | `move_to(31, 31, 0, 0)` | `get_distance` |
| --- | ---: | ---: | ---: |
| `from m_cache import *` | 164 | 407 | 6 |
| `from m_cache import` names | 164 | 406 | 5 |
| Exported | 41 | 406 | 5 |
| Exported, inlined | 38 | 406 | 5 |
| Exported, inlined, tuple | 38 | 408 | 7 |

Setup includes the import. `move_to` includes 400 ticks for its two moves.
