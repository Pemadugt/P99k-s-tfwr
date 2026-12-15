# Benchmark: snake path methods

Measured in the game with [`benchmark_m_snake.py`](benchmark_m_snake.py). All figures are ticks.

> **These figures predate two changes** to `m_snake`: the short direction names in `m_snake_presets`, and the lazy import in `get_snake_preset`. The short names shouldn't change ticks, since reading a global is free, but they haven't been re-measured. The lazy import adds a check to every `get_snake_preset` call (about 1 tick by the game's cost rules) and a one-time import on the first call. The tables below come from the earlier version, which imported the presets directly. Run the updated benchmark to get the new figures; it prints the cold-start cost and the wrapper cost.

## Summary

- A move costs 200 ticks, and every real sweep measured exactly `moves * 200 + loop`.
- **The flat preset has the cheapest logic on large fields:** at size 32, a cold first sweep costs about 55 ticks including one-time setup (21 once set up), against 98 for plain nested loops.
- **The gain is tiny:** at size 32 a cached flat sweep saves 87 ticks out of about 204,700, or 0.04%.
- **The scan is the only large saving** (40% to 75% fewer ticks), but it follows a different path and needs an action that can read side tiles.

## Method

- Sizes 3, 4, 6, 8, 12, 16, 22 and 32, set with `set_world_size()`.
- Direction pair `(North, East)`, with an empty `action()`.
- `loop` walks the path with a step that doesn't move, so only logic is counted.
- The 1-tick measurement overhead is subtracted.
- One run. Speed and Power levels weren't recorded; they change time, not tick counts.
- Correctness test on the same code: `PASS 616 checks`.

**Plain loops** means two nested `for` loops with no stored path.

## One-time setup

| Stage | Ticks |
| --- | ---: |
| `load_snake_loaders()`, once per run | 34 |
| First `get_snake_preset(North, East)` afterwards, any size | 20 |
| Same request, cached | 10 |
| First `get_snake_preset(West, South, 32)`, the slowest branch | 28 |

A cold first flat sweep costs about 55 logic ticks (34 + 20 + 1). This adds separate measurements; it wasn't timed as one step. Import time wasn't measured.

The flat preset's load cost didn't grow with size.

## Getting the path

| Size | Flat first / again | Raw (every call) | Runs first / again | Scan first / again |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 20 / 10 | 27 | 31 / 8 | 22 / 8 |
| 4 | 20 / 10 | 39 | 38 / 8 | 31 / 8 |
| 6 | 20 / 10 | 69 | 52 / 8 | 31 / 8 |
| 8 | 20 / 10 | 107 | 66 / 8 | 40 / 8 |
| 12 | 20 / 10 | 207 | 94 / 8 | 49 / 8 |
| 16 | 20 / 10 | 339 | 122 / 8 | 67 / 8 |
| 22 | 20 / 10 | 597 | 164 / 8 | 85 / 8 |
| 32 | 20 / 10 | 1187 | 234 / 8 | 112 / 8 |

## Logic per sweep

Getting the path plus walking it. Flat figures exclude the one-time 34-tick setup.

### First sweep of a size

| Size | Flat | Raw | Runs | Plain loops | Scan* |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 21 | 28 | 42 | **11** | 27 |
| 4 | 21 | 40 | 53 | **14** | 44 |
| 6 | 21 | 70 | 75 | **20** | 44 |
| 8 | **21** | 108 | 97 | 26 | 61 |
| 12 | **21** | 208 | 141 | 38 | 78 |
| 16 | **21** | 340 | 185 | 50 | 112 |
| 22 | **21** | 598 | 251 | 68 | 146 |
| 32 | **21** | 1188 | 361 | 98 | 197 |

### Later sweeps

| Size | Flat | Raw | Runs | Plain loops | Scan* |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | **11** | 28 | 19 | **11** | 13 |
| 4 | **11** | 40 | 23 | 14 | 21 |
| 6 | **11** | 70 | 31 | 20 | 21 |
| 8 | **11** | 108 | 39 | 26 | 29 |
| 12 | **11** | 208 | 55 | 38 | 37 |
| 16 | **11** | 340 | 71 | 50 | 53 |
| 22 | **11** | 598 | 95 | 68 | 69 |
| 32 | **11** | 1188 | 135 | 98 | 93 |

\* The scan walks a shorter path, so compare it by total ticks, not logic alone.

## Break-even against plain loops

Sweeps needed in one run for the flat preset to come out ahead, including the 34-tick setup:

| Size | 3 | 4 | 6 | 8 | 12 | 16 | 22 | 32 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sweeps | never | 15 | 5 | 3 | 2 | 2 | 1 | 1 |

## Walking with real moves

The path was already loaded when these were timed.

| Size | Flat / Raw | Runs | Plain loops | Scan | Scan saving vs flat |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 1,601 | 1,611 | 1,611 | 405 | 75% |
| 4 | 3,001 | 3,015 | 3,014 | 1,813 | 40% |
| 6 | 7,001 | 7,023 | 7,020 | 2,613 | 63% |
| 8 | 12,601 | 12,631 | 12,626 | 5,421 | 57% |
| 12 | 28,601 | 28,647 | 28,638 | 10,629 | 63% |
| 16 | 51,001 | 51,063 | 51,050 | 21,045 | 59% |
| 22 | 96,601 | 96,687 | 96,668 | 37,861 | 61% |
| 32 | 204,601 | 204,727 | 204,698 | 74,285 | 64% |

A real scan action calls `measure()` for the side tiles, which adds a few ticks per tile that aren't in these figures.

## Formulas

These fit every measured size. `bands` is `(ws + 2) // 3`.

| Cost | Ticks |
| --- | --- |
| Flat / raw loop | 1 |
| Runs loop | `4 * ws - 1` |
| Plain loops | `3 * ws + 2` |
| Scan loop | `8 * bands - 3` |
| Raw build | `ws * ws + 5 * ws + 3` |
| Runs first build | `7 * ws + 10` |
| Scan first build | `9 * bands + 13` |

## Raw output

```text
measurement overhead: 1
load_snake_loaders (once per run): 34
RESULT 3 flat 20 10 1 1601
RESULT 3 raw 27 27 1 1601
RESULT 3 runs 31 8 11 1611
RESULT 3 plain 0 0 11 1611
RESULT 3 scan 22 8 5 405
RESULT 4 flat 20 10 1 3001
RESULT 4 raw 39 39 1 3001
RESULT 4 runs 38 8 15 3015
RESULT 4 plain 0 0 14 3014
RESULT 4 scan 31 8 13 1813
RESULT 6 flat 20 10 1 7001
RESULT 6 raw 69 69 1 7001
RESULT 6 runs 52 8 23 7023
RESULT 6 plain 0 0 20 7020
RESULT 6 scan 31 8 13 2613
RESULT 8 flat 20 10 1 12601
RESULT 8 raw 107 107 1 12601
RESULT 8 runs 66 8 31 12631
RESULT 8 plain 0 0 26 12626
RESULT 8 scan 40 8 21 5421
RESULT 12 flat 20 10 1 28601
RESULT 12 raw 207 207 1 28601
RESULT 12 runs 94 8 47 28647
RESULT 12 plain 0 0 38 28638
RESULT 12 scan 49 8 29 10629
RESULT 16 flat 20 10 1 51001
RESULT 16 raw 339 339 1 51001
RESULT 16 runs 122 8 63 51063
RESULT 16 plain 0 0 50 51050
RESULT 16 scan 67 8 45 21045
RESULT 22 flat 20 10 1 96601
RESULT 22 raw 597 597 1 96601
RESULT 22 runs 164 8 87 96687
RESULT 22 plain 0 0 68 96668
RESULT 22 scan 85 8 61 37861
RESULT 32 flat 20 10 1 204601
RESULT 32 raw 1187 1187 1 204601
RESULT 32 runs 234 8 127 204727
RESULT 32 plain 0 0 98 204698
RESULT 32 scan 112 8 85 74285
flat first_get (West, South, 32): 28
```
