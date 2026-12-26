# `export_embedded_m_cache.py`

Generates a paste-in block of the `m_cache` (or `m`) utilities. The functions in the block need no import. A block built for [several world sizes](#several-world-sizes) brings its own `request_ws_update()`; other blocks need none.

Run it on your computer with Python 3, not inside the game.

## Which functions depend on the world size

| Functions | `-w` | Works on | Header tag |
| --- | --- | --- | --- |
| `bounded_move_x`, `bounded_move_y`, `bounded_move_to` | Not needed | Any size | `[any size]` |
| Everything else, one size | `-w 32` | That size only | `[32]` |
| Everything else, several sizes, with tables | `-w 8,16,32` | The listed sizes, after `request_ws_update()` | `[8,16,32]` |
| Everything else, several sizes, no tables | `-w 8,16,32` | Every size from 3 to 32, after `request_ws_update()` | `[3-32]` |

One block can hold bounded moves and size-dependent functions. The header tags each one, so you can see what `set_world_size()` affects. A block has no tables when you use `-b m`, or export only offset functions.

## Quick start

```bash
python export_embedded_m_cache.py -w 32 -f move_to:input=tuple:return=true -f get_distance
```

Run the commands on this page from the `m_cache/tools/` folder. This writes `m_embed_32.py` next to the exporter and prints its path. A block with only bounded moves is named `m_embed_any.py`:

```bash
python export_embedded_m_cache.py -f bounded_move_to:input=tuple:return=true
```

Then:

1. Paste the block at the **top level** of your game script, above the code that uses it.
2. Delete the exported names from your `m_cache` / `m` import. If you then import nothing else from it, delete the import and `request_ws_update()` too.

## Options

| Option | Meaning | Default |
| --- | --- | --- |
| `-w`, `--world-size` | Farm size, 3 to 32, or several such as `8,16,32` | required, except for bounded moves only |
| `-f`, `--features` | One feature and its settings; repeat for more | required |
| `-b`, `--backend` | `m_cache` (lookup tables) or `m` (arithmetic, no tables) | `m_cache` |
| `--out` | Output path (overwrites) | `m_embed_<sizes>.py`, such as `m_embed_8_16_32.py`; `m_embed_any.py` for bounded moves only; `m_embed_all.py` for several sizes without tables |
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

## Several world sizes

```bash
python export_embedded_m_cache.py -w 8,16,32 -f move_to
```

The block builds the tables for all three sizes once and defines `request_ws_update()` to switch between them.

```python
# the block is pasted above this line
set_world_size(8)
request_ws_update()      # without this, move_to still uses the old size
move_to(5, 7)
```

- **The last line of the block calls `request_ws_update()`**, so you only call it again after a size change.
- **With tables, the farm must be a listed size** when that line runs. Add your starting size to `-w`, or call `set_world_size()` above the block. An unlisted size stops the script with a key error.
- **It returns what `m_cache` returns**, `(delta_moves, distances)`, or only the table the block uses. With `-b m` it returns `ws // 2`, like `m`.
- **Don't also import `request_ws_update`.** The import would replace the block's function. If you still need other names from the module, use `import m_cache` and call `m_cache.request_ws_update()` as well.
- **Per-call ticks match a single-size block.** The sizes share their step tuples, which keeps setup low.

| Block | Setup: size 32 only | Setup: sizes 8, 16, 32 |
| --- | ---: | ---: |
| `move_to` | 36 | 45 |
| `move_to`, `get_distance` | 38 | 52 |

A call to `request_ws_update()` with no argument costs 2 ticks, or 1 in a block with only offset functions.

## Custom operations

The export has no per-step operation. If your script uses an `enable_*` operation, keep importing `m_cache` or `m`.

## Rules for the pasted block

- **Mind the size tags.** A `[32]` function takes wrong routes or gives wrong results on another size, so re-export after a size change. An `[8,16,32]` or `[3-32]` function needs `request_ws_update()` after each change. `[any size]` functions need nothing.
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
