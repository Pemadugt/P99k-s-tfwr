# Benchmark: `m_cache` vs plain `m`

This document records the measured tick costs and explains the trade-off between the cached movement presets in `m_cache` and the per-call route calculation in `m.py`.

## Summary

On the tested **32×32 farm**, both utilities take the same shortest wrapped route. For the tested two-axis corner trip, `m_cache` saves **6 logic ticks** (407 total ticks versus 413 for plain `m`). Its cost is a larger first-use setup: **76 ticks** for `m_cache.request_ws_update(ws)`, compared with **2 ticks** for plain `m`.

For the tested workload, the 74-tick additional setup cost is repaid after **13 comparable two-axis movement calls**, assuming a 6-tick saving per call.

> **Where the figures come from.** The first version of this benchmark was measured in the game. The figures were updated on 25 December 2026 by running the same script in the [TFWR_Simulator](https://github.com/MengLeiFudge/TFWR_Simulator) headless C# simulator (game build `26732695`). On an earlier version of the code the simulator gave the same values as the in-game run. The current figures have not been re-measured in the game.

## Test environment and method

- World size: **32**
- Repeat count: **20** for zero-distance and corner round-trip averages
- Helper calls: **100** for each distance and offset measurement
- Tick source: in-game `get_tick_count()` with the Timing unlock
- Movement cost: **200 ticks per `move()`**

The script imports `m_cache` with `*`, so each `get_tick_count()` and `quick_print()` call costs 1 tick. Each timed total includes one such call, which makes single measurements 1 tick higher than with named imports. Both utilities are timed the same way.

The in-game benchmark script is available in [`benchmark_m_cache_vs_m.py`](benchmark_m_cache_vs_m.py). Paste its contents into The Farmer Was Replaced. For a genuine cold-start measurement, run it in a fresh program execution before another script initializes the preset module.

## `m_cache` versus plain `m`

| Operation | `m_cache` | Plain `m` | Difference |
| --- | ---: | ---: | ---: |
| First `request_ws_update(ws)` | 76 | 2 | `m_cache` costs 74 more initially |
| `get_axis_distance(0, 31)` average | **2.03** | 4.03 | `m_cache` saves 2.00 |
| `get_distance(31, 31, 0, 0)` average | **5.03** | 9.03 | `m_cache` saves 4.00 |
| `get_coordinate_by_offset(3, -2, 0, 31)` average | 5.03 | 5.03 | Tie |
| Zero-distance `move_to()` average | **6.15** | 12.15 | `m_cache` saves 6.00 |
| Corner trip `(0, 0) → (31, 31)` | **407** | 413 | `m_cache` saves 6 ticks |
| Corner round-trip average per leg | **406.08** | 412.08 | `m_cache` saves 6.00 |
| Corner round-trip logic average per leg | **6.08** | 12.08 | `m_cache` saves 6.00 |

The movement results show that both utilities make the same two wrap-around moves on the corner trip. The difference is route-selection logic, not movement count. The 200-tick cost of each move dominates the total trip, which is why a six-tick logic saving is a small percentage of the full trip.

The helper results follow the implementation differences:

- `m_cache.get_axis_distance()` reads a prepared distance table, saving about 2 ticks.
- `get_distance()` performs the axis calculation twice, saving about 4 ticks total.
- Coordinate offsetting uses the same modulo-based arithmetic in both utilities, so it is a tie.
- The zero-distance test contains no movement cost and exposes the difference in function logic more clearly.

The repeated averages include the benchmark loop's small per-iteration overhead. The two implementations were tested with the same harness, so the relative differences are the useful comparison.

## Preset initialization and lookup costs

The normal `m_cache.request_ws_update(ws)` path loads a **prebuilt preset**. Its measured costs were:

| Prebuilt-preset stage | Ticks | What it does |
| --- | ---: | --- |
| `_load_preset_loaders()` | **35** | Defines the `_load_world0()` through `_load_world32()` loader functions. |
| First `load_world_policy_preset(ws)` after loader setup | **42** | Runs the selected world's loader and stores its move and distance pair in the per-size cache. |
| Same preset lookup after caching | **5** | Returns the cached pair. |
| First `request_ws_update(ws)` from a fresh run | **76** | End-to-end cold start: sets up the loaders, loads this world's preset and updates the main module's world-size state. |
| Plain `m.request_ws_update(ws)` | **2** | Updates `_ws` and `_half`; it does not create any table. |

**Use 76 ticks as the measured end-to-end cold-start cost.** The two separately timed stages add to 77, one more than the direct measurement, because each timing includes its own 1-tick `get_tick_count()` call. They are stages of the same first-use path and must not be added on top of the 76 ticks.

These figures do not include the import. With named imports of `request_ws_update` and `move_to`, importing costs 22 ticks for `m_cache` and 15 for `m`.

### Alternative: compute a preset

`compute_world_policy_presets()` is a separate path, not part of `m_cache.request_ws_update()`. Its measured costs were:

| Compute-preset stage | Ticks | What it does |
| --- | ---: | --- |
| `_load_computing_components()` | **37** | Builds the reusable East/North and West/South direction templates. |
| First `compute_world_policy_presets(ws)` after component setup | **147** | Builds both tables for this world size, as lists, and caches them. |
| Same computed-preset lookup after caching | **4** | Returns the previously computed pair. |

Setup plus first build is **184 ticks**, well above the 76 of the prebuilt path. The computed path is for debugging and for seeing how the presets were generated; normal movement does not use it.

The prebuilt loader path and computed-preset path are alternatives. **Do not add their costs together.**

## Break-even point

The measured additional first-use cost of `m_cache` compared with plain `m` is:

```text
76 - 2 = 74 ticks
```

For the tested two-axis `move_to()` pattern, `m_cache` saves about 6 ticks per call:

```text
ceil(74 / 6) = 13 movement calls
```

At 12 calls, the savings total 72 ticks, leaving `m_cache` 2 ticks behind. At 13 calls, the savings total 78 ticks, putting it 4 ticks ahead. Counting the 7 extra ticks of the import as well, break-even moves to 14 calls.

| Repeated operation | Saving per call | Calls to repay 74 ticks |
| --- | ---: | ---: |
| Two-axis `move_to()` like this benchmark | 6 ticks | **13** |
| `get_distance()` | 4 ticks | **19** |
| `get_axis_distance()` | 2 ticks | **37** |
| `get_coordinate_by_offset()` | 0 ticks | No payback from this helper alone |

For mixed workloads, add the savings from each operation. The cache pays for itself once accumulated savings reach at least 74 ticks. This is specific to the measured 32×32 workload and should not be treated as a universal threshold for every farm size or route pattern.

## Functional differences to consider

- **Distance calculation differs.** `m_cache.get_axis_distance()` reads a prepared distance table; plain `m.get_axis_distance()` recomputes the wrapped distance using modulo and a comparison.
- **Offset calculation is effectively identical.** Both use modulo arithmetic, which matches the measured tie.
- **Plain `m` still stores world-size values.** “Non-caching” means it does not cache a route for every possible coordinate delta. It still stores `_ws` and `_half` after initialization.

`m.request_ws_update()` reads `get_world_size()` when the argument is omitted.

## Earlier operation-cost-model comparisons

These tables are separate from the in-game `m_cache` versus plain `m` measurements above. They are operation-cost-model estimates for earlier community implementations, not live averages from the current benchmark.

### 32×32 farm: average over every start and target tile

| Function | Wraps | Average moves | Logic ticks | Total ticks |
| --- | --- | ---: | ---: | ---: |
| **`m_cache`, start coordinates supplied** | Yes | **16.00** | **6** | **3,206** |
| `m_cache`, defaults | Yes | 16.00 | 8 | 3,208 |
| Fedyakin’s `move_to` | Yes | 16.00 | 22.9 | 3,223 |
| Step-until-there `while` loops | No | 21.31 | 54.6 | 4,317 |
| `go_to` with `if`/`else` | No | 21.31 | 112.6 | 4,375 |

### 10×10 farm: average over every start and target tile

| Function | Wraps | Average moves | Logic ticks | Total ticks |
| --- | --- | ---: | ---: | ---: |
| **`m_cache`, start coordinates supplied** | Yes | **5.00** | **6** | **1,006** |
| `m_cache`, defaults | Yes | 5.00 | 8 | 1,008 |
| Fedyakin’s `move_to` | Yes | 5.00 | 22.8 | 1,023 |
| Mrony’s `moveTo` (fixed to size 10) | Yes | 5.00 | 30.4 | 1,030 |
| Step-until-there `while` loops | No | 6.60 | 25.2 | 1,345 |
| `go_to` with `if`/`else` | No | 6.60 | 39.0 | 1,359 |

### Single corner trip: (0, 0) to (31, 31), 32×32

| Method | Wraps? | Moves | Total ticks |
| --- | --- | ---: | ---: |
| **`m_cache`** | Yes | **2** | **407** |
| Fedyakin | Yes | 2 | 426 |
| Non-wrapping `while` loops | No | 62 | 12,536 |

The older community comparisons came from a 2024 [Steam discussion](https://steamcommunity.com/app/2060160/discussions/0/4336483289189956704/) (Fedyakin, Mrony, and the `while` loops posted by N0ma13) and the [basic codes page](https://thefarmerwasreplaced.com/basic-codes/) (`go_to`). Newer versions of those implementations may exist.

## Practical conclusion

- Choose **`m_cache`** for long-running scripts that repeatedly move between arbitrary coordinates or call distance helpers. Its preset setup is paid back by repeated calls.
- Choose **plain `m`** for short scripts, infrequent movement, or workloads dominated by coordinate offsets where the cache does not provide a measured per-call saving.
- For predictable full-field sweeps, direct `move()` calls may be simpler and cheaper than either utility.
- These utilities assume an open, wrapping farm. They are not intended for mazes or the dinosaur hat. The preset range is world sizes 3 through 32, with coordinates from `0` through `ws - 1`.
