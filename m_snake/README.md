# Snake utils (`m_snake`)

Ready-made snake paths for **The Farmer Was Replaced**. Pick a line direction and a next-line direction, and walk every tile of the field.

```python
from m_snake import *

def action():
    if can_harvest():
        harvest()

for d in get_snake_preset(North, East):
    action()
    move(d)
action()
```

## What's in it

| Function | What you get |
| --- | --- |
| `get_snake_preset(main_dir, next_line_dir, ws)` | Embedded flat tuple of directions, cached. Sizes 3 to 32 (0 to 2 give an empty tuple). Loads `m_snake_presets` on its first call. |
| `compute_raw_snake_preset(ws, main_dir, next_line_dir)` | The same path as a new list, computed on every call. |
| `compute_snake_preset(ws, initilal_direction, next_line_dir)` | The same path as `(direction, count)` pairs, cached. |
| `get_snake_scan(ws, initilal_direction, next_line_dir)` | A shorter path for actions that can also read the two side tiles, cached. |

## Which one?

- **Fast full-field sweep:** `get_snake_preset`. It had the lowest logic cost on sizes 22 and 32, even on first use.
- **No extra files, small fields:** two plain nested loops are just as good.
- **Reading neighbours with `measure(direction)`:** `get_snake_scan` needed 40% to 75% fewer ticks in the benchmark.

Moving dominates: at size 32 the full-path methods are within 0.6% of each other. See [BENCHMARK.md](BENCHMARK.md).

## Speed and Power

`Unlocks.Speed` and `Items.Power` change how long a sweep takes on the clock, not which method wins. See [Speed and Power](GUIDE.md#speed-and-power).

## Files

- [`m_snake.py`](m_snake.py): the module you import.
- [`m_snake_presets.py`](m_snake_presets.py): embedded flat paths (about 313 KB). `m_snake` imports it the first time you call `get_snake_preset`.
- [`test_m_snake.py`](test_m_snake.py): in-game correctness test.
- [`benchmark_m_snake.py`](benchmark_m_snake.py): in-game tick benchmark.
- [`GUIDE.md`](GUIDE.md): how to use every function.
- [`BENCHMARK.md`](BENCHMARK.md): measured results.
