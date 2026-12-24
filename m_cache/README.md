# P99k’s Moving Utils (`m_cache`)

Shortest wrap-around movement for **The Farmer Was Replaced**. `m_cache` uses prepared direction presets to reduce the logic needed to choose a route, while still taking the shortest path across the farm edges.

```python
from m_cache import *

ws = get_world_size()
request_ws_update(ws)
move_to(2, 1)
```

## Why use it?

- **Take the shorter route.** Movement wraps around the farm, so travelling across an edge can replace a long walk through the middle.
- **Keep route selection lightweight.** Instead of recalculating the wrapped delta and direction on every call, `m_cache` looks up a prepared direction sequence.
- **Reuse known coordinates.** Pass `from_x` and `from_y` to `move_to()` when you already know the drone's position and want to avoid position reads.
- **More than movement.** The module also provides distance calculations, wrapped coordinate offsets, and a configurable per-step operation.
- **Paste-in export.** [`export_embedded_m_cache.py`](export_embedded_m_cache.py) builds a single-world-size embedded block that will on top of your code and needs no import or setup call. See [EXPORT.md](EXPORT.md).
- **Choose the right tool.** The non-caching [`m.py`](m.py) implementation has much cheaper initialization. `m_cache` pays a one-time preset cost in exchange for cheaper repeated movement and distance calls.

## See the details

- **[GUIDE.md](GUIDE.md)** explains how to use the utilities, their functions, arguments, and initialization.
- **[BENCHMARK.md](BENCHMARK.md)** contains the measured comparison between `m_cache` and plain `m`, preset loading and computation costs, benchmark methodology, and break-even analysis.

## Repository files

- [`m_cache.py`](m_cache.py): cached movement utility.
- [`m_cache_presets.py`](m_cache_presets.py): prebuilt movement and distance presets, and the movement preset computation.
- [`m.py`](m.py): non-caching movement utility version for lightweight scripts and comparisons.
- [`GUIDE.md`](GUIDE.md): usage documentation.
- [`BENCHMARK.md`](BENCHMARK.md): performance results and analysis.
- [`export_embedded_m_cache.py`](export_embedded_m_cache.py): generates paste-in embedded blocks on your computer.
- [`EXPORT.md`](EXPORT.md): exporter options and limits.

`request_ws_update()` is required before using movement, distance, or offset functions. Call it again if the farm size changes.
