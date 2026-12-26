# P99k’s Moving Utils (`m_cache`)

Shortest wrap-around movement for **The Farmer Was Replaced**. `m_cache` uses prepared direction presets to reduce the logic needed to choose a route, while still taking the shortest path across the farm edges.

```python
# request_ws_update must be imported
from m_cache import request_ws_update, move_to

request_ws_update()    # again after every world size change
move_to(2, 1)
```

Import the functions by name. A wildcard import (`from m_cache import *`) makes `get_time()`, `get_tick_count()` and `quick_print()` cost 1 tick per call instead of 0; `move()` and other built-ins are unchanged. `m` is imported the same way; see [How to import](docs/GUIDE.md#how-to-import).

## Why use it?

- **Take the shorter route.** Movement wraps around the farm, so travelling across an edge can replace a long walk through the middle.
- **Keep route selection lightweight.** Instead of recalculating the wrapped delta and direction on every call, `m_cache` looks up a prepared direction sequence.
- **Reuse known coordinates.** Pass `from_x` and `from_y` to `move_to()` when you already know the drone's position and want to avoid position reads.
- **More than movement.** The module also provides distance calculations, wrapped coordinate offsets, and a configurable per-step operation.
- **Paste-in export.** [`export_embedded_m_cache.py`](tools/export_embedded_m_cache.py) builds a block that needs no import or setup call. The bounded moves it exports work on any world size; every other function is built for one size, or for several with a `request_ws_update()` to switch between them. See [EXPORT.md](docs/EXPORT.md).
- **Choose the right tool.** The non-caching [`m.py`](m.py) implementation has much cheaper initialization. `m_cache` pays a one-time preset cost in exchange for cheaper repeated movement and distance calls.

`request_ws_update()` is required before using movement, distance, or offset functions. Call it again if the farm size changes. The one exception is [the bounded moves in `m`](docs/GUIDE.md#bounded-moves-in-m), which don't use the world size.

## See the details

- **[GUIDE.md](docs/GUIDE.md)** explains how to use the utilities, their functions, arguments, and initialization.
- **[BENCHMARK.md](docs/BENCHMARK.md)** contains the measured comparison between `m_cache` and plain `m`, preset loading and computation costs, benchmark methodology, and break-even analysis.

## Repository files

The three files at the top of this folder are the ones you paste into the game. The folders only organise the repository: the game keeps all code files side by side, under the same names.

**Game files**

- [`m_cache.py`](m_cache.py): cached movement utility.
- [`m_cache_presets.py`](m_cache_presets.py): prebuilt movement and distance presets, needed by `m_cache`.
- [`m.py`](m.py): non-caching movement utility version for lightweight scripts and comparisons.

**[`docs/`](docs)**

- [`GUIDE.md`](docs/GUIDE.md): usage documentation.
- [`BENCHMARK.md`](docs/BENCHMARK.md): performance results and analysis.
- [`EXPORT.md`](docs/EXPORT.md): exporter options and limits.

**[`tools/`](tools)**

- [`export_embedded_m_cache.py`](tools/export_embedded_m_cache.py): generates paste-in blocks on your computer.
- [`benchmark_m_cache_vs_m.py`](tools/benchmark_m_cache_vs_m.py): in-game benchmark of `m_cache` against `m`.
- [`m_cache_presets_compute.py`](tools/m_cache_presets_compute.py): optional, builds the same presets with loops for debugging.

**[`history/`](history)**

- Outdated versions, kept for reference. Nothing imports them.
