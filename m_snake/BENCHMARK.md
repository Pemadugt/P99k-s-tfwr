# Benchmark: m_snake

How many ticks the `m_snake` paths cost in The Farmer Was Replaced, measured in the game with [`benchmark_m_snake.py`](benchmark_m_snake.py).

A tick is the game's unit of time. Without Speed upgrades or Power the game runs 400 ticks per second, so 204,601 ticks is about 511 seconds. Every `move()`, `plant()` and `harvest()` costs 200 ticks. This document calls everything else your code does, such as `for` loops, `if` checks and indexing, **code ticks**.

> **The figures below were measured before two changes to `m_snake`:** `m_snake_presets` now uses the short names `n`, `s`, `e` and `w`, and `get_snake_preset` imports `m_snake_presets` on its first call. Short names shouldn't change a single tick, since reading a global is free. The import adds about 1 tick to every `get_snake_preset` call and a one-time cost to the first call. Run the updated `benchmark_m_snake.py`, and the **Flat** columns are the ones that will move. The other methods don't touch the presets file.

## Summary

- **Walking decides your sweep time.** At size 32 a full-field sweep is 1,023 moves, which is 204,600 ticks. Choosing a different path method changes the total by at most 1,187 ticks, about 3 seconds at base speed and 0.6%.
- **`get_snake_preset` has the lowest code cost for a 32x32 farm:** 11 ticks per sweep once the path is loaded, against 98 for two plain nested loops. That saves 87 ticks, less than half of one move.
- **`compute_raw_snake_preset` is the most expensive way to get a full path** (1,187 ticks at size 32), because it builds the list again on every call.
- **`get_snake_scan` is the only big saving:** 371 moves instead of 1,023 at size 32, which is 64% fewer ticks. It only helps when your action can work from a neighbouring tile with `measure(direction)`, such as looking for dead pumpkins.

## Which method should I use?

| Your situation | Use | Why |
| --- | --- | --- |
| Till, plant, water or harvest every tile, repeatedly, on a 32x32 farm | `get_snake_preset` | Lowest code cost per sweep, and the tuple is built once |
| Only sweeping a few times in a run, or on a very small farm (sizes 3 to 6) | Two plain nested loops | No preset to load, and they cost less than the preset until you've swept 3 to 15 times (see [Break-even](#break-even-against-plain-loops)) |
| Many drones, one line each | `compute_snake_preset` | One `(direction, count)` entry per line, so a drone loops over a single line |
| You need to change the path, such as skipping tiles | `compute_raw_snake_preset` | Returns a new list that you can edit. Costs more on every call |
| Reading tiles with `measure(direction)`, such as dead pumpkins, petal counts or cactus sizes | `get_snake_scan` | Walks about a third of the moves and reads three tiles per step |

## What each method is

| Name in the tables | Call | Returns | Cached? |
| --- | --- | --- | --- |
| **Flat** | `get_snake_preset(North, East, ws)` | One tuple of `ws * ws - 1` directions | Yes. Loaded from `m_snake_presets` |
| **Raw** | `compute_raw_snake_preset(ws, North, East)` | The same path as a new list | No. Built on every call |
| **Runs** | `compute_snake_preset(ws, North, East)` | `(direction, count)` pairs, two per line | Yes |
| **Scan** | `get_snake_scan(ws, North, East)` | 7-item entries for a 3-wide scan | Yes |
| **Plain loops** | none | Two nested `for` loops with no stored path | Not applicable |

All methods except the scan walk the same `ws * ws - 1` moves. Plain loops are the loop in `benchmark_m_snake.py`:

```python
def sweep_plain(ws):
    edge = ws - 1
    main_dir = North
    other_dir = South
    for _ in range(edge):
        for _ in range(edge):
            action()
            step(main_dir)
        action()
        step(East)
        main_dir, other_dir = other_dir, main_dir
    for _ in range(edge):
        action()
        step(main_dir)
    action()
```

## How it was measured

1. The benchmark ran in a fresh program, on a farm set to each size with `set_world_size()`, for sizes 3, 4, 6, 8, 12, 16, 22 and 32.
2. Every method used the `(North, East)` pair, with an `action()` that does nothing, so only the path and the moving are counted.
3. For each method it recorded the ticks to get the path the **first time**, the ticks to get it **again**, the ticks to walk it **without moving** (code ticks only), and the ticks to walk it **with real moves**.
4. The 1 tick taken by the timing lines is subtracted from every figure.

To repeat it, create `m_snake`, `m_snake_presets` and `benchmark_m_snake` in the game, paste each file in, and run `benchmark_m_snake` on its own. **It resets your farm.** The printed `RESULT` lines have the columns `size method first_get second_get loop sweep`. The test `test_m_snake` passed on the code that was benchmarked.

## 1. How much walking each path does

Every move is 200 ticks. The scan walks about a third as far, because its lines are 3 tiles apart.

| Size | Tiles | Full-path moves | Full-path move ticks | Scan moves | Scan move ticks | Moves saved by the scan |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 9 | 8 | 1,600 | 2 | 400 | 75% |
| 4 | 16 | 15 | 3,000 | 9 | 1,800 | 40% |
| 6 | 36 | 35 | 7,000 | 13 | 2,600 | 63% |
| 8 | 64 | 63 | 12,600 | 27 | 5,400 | 57% |
| 12 | 144 | 143 | 28,600 | 53 | 10,600 | 63% |
| 16 | 256 | 255 | 51,000 | 105 | 21,000 | 59% |
| 22 | 484 | 483 | 96,600 | 189 | 37,800 | 61% |
| 32 | 1,024 | 1,023 | 204,600 | 371 | 74,200 | 64% |

"Full path" is Flat, Raw, Runs and Plain loops. They all make the same moves.

## 2. One-time setup

Paid once per run, by the first `get_snake_preset` call.

| Stage | Code ticks | What it does |
| --- | ---: | --- |
| `load_snake_loaders()` | 34 | Defines the loader functions for every size |
| First `get_snake_preset(North, East)` after that, any size | 20 | Runs the loader for that size and stores the tuple |
| Same request again | 10 | Returns the stored tuple |
| First `get_snake_preset(West, South, 32)` | 28 | The last branch inside a loader, so the slowest one |

A first flat sweep therefore costs about 55 code ticks (34 + 20 + the loop's 1). These were timed separately, not as one step. The cost to load the file itself wasn't measured. The cost of getting a preset doesn't grow with the farm size.

## 3. Getting the path

Code ticks to ask for the path, before walking it.

| Size | Flat: first call | Flat: cached | Raw: every call | Runs: first call | Runs: cached | Scan: first call | Scan: cached |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 20 | 10 | 27 | 31 | 8 | 22 | 8 |
| 4 | 20 | 10 | 39 | 38 | 8 | 31 | 8 |
| 6 | 20 | 10 | 69 | 52 | 8 | 31 | 8 |
| 8 | 20 | 10 | 107 | 66 | 8 | 40 | 8 |
| 12 | 20 | 10 | 207 | 94 | 8 | 49 | 8 |
| 16 | 20 | 10 | 339 | 122 | 8 | 67 | 8 |
| 22 | 20 | 10 | 597 | 164 | 8 | 85 | 8 |
| 32 | 20 | 10 | 1,187 | 234 | 8 | 112 | 8 |

Raw never gets cheaper, because it builds the whole list every time. At size 32 that's 1,187 ticks per call, about 6 moves' worth.

## 4. Code ticks per sweep

Getting the path plus walking it, without counting the 200 ticks per move. **Bold** is the lowest in the row. The scan walks a shorter path, so its column only means something next to the move counts in section 1.

### First sweep of a size

The flat preset's one-time 34-tick setup (section 2) is not included.

| Size | Flat | Raw | Runs | Plain loops | Scan |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 21 | 28 | 42 | **11** | 27 |
| 4 | 21 | 40 | 53 | **14** | 44 |
| 6 | 21 | 70 | 75 | **20** | 44 |
| 8 | **21** | 108 | 97 | 26 | 61 |
| 12 | **21** | 208 | 141 | 38 | 78 |
| 16 | **21** | 340 | 185 | 50 | 112 |
| 22 | **21** | 598 | 251 | 68 | 146 |
| 32 | **21** | 1,188 | 361 | 98 | 197 |

### Later sweeps of a size

| Size | Flat | Raw | Runs | Plain loops | Scan |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | **11** | 28 | 19 | **11** | 13 |
| 4 | **11** | 40 | 23 | 14 | 21 |
| 6 | **11** | 70 | 31 | 20 | 21 |
| 8 | **11** | 108 | 39 | 26 | 29 |
| 12 | **11** | 208 | 55 | 38 | 37 |
| 16 | **11** | 340 | 71 | 50 | 53 |
| 22 | **11** | 598 | 95 | 68 | 69 |
| 32 | **11** | 1,188 | 135 | 98 | 93 |

Where two columns share the lowest figure, both are bold.

## 5. Whole sweep with real moves

The total for one later sweep: the cached path (section 3) plus the walk, with the 200 ticks per move included. **Bold** is the lowest. The last two columns give seconds at base speed (400 ticks per second). A Speed upgrade or Power changes how long a tick takes, not how many there are, so the ticks above still apply.

| Size | Flat | Raw | Runs | Plain loops | Scan | Scan saving vs Flat | Flat in seconds | Scan in seconds |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | **1,611** | 1,628 | 1,619 | **1,611** | 413 | 74% | 4.0 s | 1.0 s |
| 4 | **3,011** | 3,040 | 3,023 | 3,014 | 1,821 | 40% | 7.5 s | 4.6 s |
| 6 | **7,011** | 7,070 | 7,031 | 7,020 | 2,621 | 63% | 17.5 s | 6.6 s |
| 8 | **12,611** | 12,708 | 12,639 | 12,626 | 5,429 | 57% | 31.5 s | 13.6 s |
| 12 | **28,611** | 28,808 | 28,655 | 28,638 | 10,637 | 63% | 71.5 s | 26.6 s |
| 16 | **51,011** | 51,340 | 51,071 | 51,050 | 21,053 | 59% | 127.5 s | 52.6 s |
| 22 | **96,611** | 97,198 | 96,695 | 96,668 | 37,869 | 61% | 241.5 s | 94.7 s |
| 32 | **204,611** | 205,788 | 204,735 | 204,698 | 74,293 | 64% | 511.5 s | 185.7 s |

Between the full-path methods the totals differ by about 1% on a size-3 farm and 0.6% on a size-32 farm, almost all of it from Raw. A real scan action calls `measure()` on each tile it reads, which costs extra ticks per tile that these figures don't include.

## 6. Break-even against plain loops

How many sweeps in one run until the flat preset has cost fewer code ticks in total than plain loops, counting the 34-tick setup and the 20-tick first load. The sweeps count from a fresh start.

| Size | 3 | 4 | 6 | 8 | 12 | 16 | 22 | 32 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sweeps needed | never | 15 | 5 | 3 | 2 | 2 | 1 | 1 |

On a 32x32 farm the flat preset is ahead from the first sweep. On a size-3 farm, plain loops win every time.

## 7. Estimating other sizes

These formulas fit every size measured. `bands` is `(ws + 2) // 3`.

| What | Code ticks |
| --- | --- |
| Walking a Flat or Raw path (no moves) | 1 |
| Walking Runs | `4 * ws - 1` |
| Plain loops | `3 * ws + 2` |
| Walking Scan | `8 * bands - 3` |
| Raw, building the list | `ws * ws + 5 * ws + 3` |
| Runs, first build | `7 * ws + 10` |
| Scan, first build | `9 * bands + 13` |

For a 20x20 farm, Raw costs `20 * 20 + 5 * 20 + 3` = 503 code ticks to build on every call, and Plain loops cost `3 * 20 + 2` = 62.

## Raw output

The printed lines of the run, from before the two changes at the top.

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
