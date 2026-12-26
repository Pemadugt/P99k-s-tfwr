# m_cache guide for The Farmer Was Replaced

m_cache turns wrap-around movement into a table lookup, so `move_to` costs 6 to 8 ticks of logic plus 200 per step. This guide covers setup, every function, custom per-step operations and advanced patterns. It describes the code last updated on 25 December 2026.

## Setup

Setup takes two steps, and the file names must match exactly because `m_cache` imports `m_cache_presets` by name.

1. In The Farmer Was Replaced, create two code files named `m_cache` and `m_cache_presets`.
2. Paste the matching code into each file. The source lives in this repository's `m_cache/` folder as `m_cache.py` and `m_cache_presets.py`.

| File | Role | Do you import it? |
| --- | --- | --- |
| `m_cache` | The main module: movement, distance and offset functions | Yes, this is the only import you need |
| `m_cache_presets` | Dependency: stores the move and distance tables for each world size | No, `m_cache` loads it for you |
| `m_cache_presets_compute` | Optional, for debugging (in the repository's `tools/` folder): builds the same tables with loops. Not needed to use `m_cache` | Only to inspect or check the tables |

The module supports world sizes from 3 to 32, so keep the farm at 3 or larger.

## Using m_cache in your code

### How to import

Import the functions you use by name, then tell the module the world size with `request_ws_update()` before the first move.

```python
from m_cache import request_ws_update, move_to, get_distance

request_ws_update()    # reads get_world_size() itself
move_to(2, 1)          # shortest wrap-around route to tile (2, 1)
```

`m` is imported the same way. It takes `request_ws_update()` too, and only needs the `m` file.

```python
from m import request_ws_update, move_to, bounded_move_to

request_ws_update()
move_to(2, 1)
```

| Style | Works? | Extra cost |
| --- | --- | --- |
| `from m_cache import move_to` | Yes, recommended | none |
| `import m_cache`, then `m_cache.move_to(2, 1)` | Yes | none measured |
| `from m_cache import *` | Yes, but avoid it | 1 tick on each call to `get_time()`, `get_tick_count()` and `quick_print()` |

- **Don't import the `_` variables**, such as `_ws`. You get a copy taken at import time, before `request_ws_update()` has run.
- **Don't import the same name twice, or from both `m` and `m_cache`.** The later import replaces the earlier one, each call to that name then costs 1 extra tick, and the function fails unless its own module was set up. To compare the two modules, use `import m` and `import m_cache`, and set up each.
- **Import custom `enable_*` functions by name** from the module that defines them. See [Custom operations](#custom-operations).

Costs were measured in the TFWR_Simulator headless simulator, not in the live game.

### Setting the world size

`request_ws_update(new_ws)` stores the world size and loads the move and distance tables for it. In `m_cache` it returns `(delta_moves, distances)`, the two loaded tables, for debugging. In `m` it returns `ws // 2`. Both return values cost nothing extra. Called with no argument, it reads `get_world_size()` itself.

Two rules keep the module working:

- Call `request_ws_update()` once at the start of your program. Until you do, the module's internal cache holds placeholder text, and moves, distances and offsets will misbehave.
- Call it again whenever the world size changes, for example after a reset or when you run simulations with a different farm size.

The first request for a given world size loads its tables once. Later requests for the same size reuse the stored tables, so switching back and forth between sizes is cheap.

## Function reference

Every moving function takes the shortest way around the wrapping farm. Tick costs below are taken from the comments in the source; each `move()` adds its own 200 ticks on top.

| Function | What it does | Logic cost |
| --- | --- | --- |
| `enable_no_operation()` | Turns the per-step operation off (the default) | 1 tick |
| `move_to(to_x, to_y, from_x, from_y)` | Moves along x, then along y, to a tile | 6 ticks with all arguments, 8 with the defaults |
| `move_x(to_x, from_x)` | Moves along x only | about 3 ticks |
| `move_y(to_y, from_y)` | Moves along y only | about 3 ticks |
| `get_axis_distance(from_a, to_b)` | Number of moves between two coordinates on one axis | 2 ticks |
| `get_distance(x_tile2, y_tile2, x_tile1, y_tile1)` | Number of moves between two tiles (x plus y) | 5 ticks with all arguments |
| `get_x_axis_by_offset(offset, from_x)` | The x coordinate after shifting by an offset, wrapped | 2 ticks with all arguments |
| `get_y_axis_by_offset(offset, from_y)` | The y coordinate after shifting by an offset, wrapped | 2 ticks with all arguments |
| `get_coordinate_by_offset(offset_x, offset_y, from_x, from_y)` | Both coordinates after an offset, as `(x, y)` | 5 ticks with all arguments, 7 with the defaults |
| `request_ws_update(new_ws)` | Tells the module the world size; returns `(delta_moves, distances)` for debugging | cost is complicated and depends on many factors. See **[BENCHMARK.md](BENCHMARK.md)** |

When `from_x` and `from_y` are left out, they default to the drone's current position, and reading the position adds its own tick cost. Passing them yourself is the cheaper form.

Four details about calling these functions:

- Coordinates must be between `0` and `ws - 1`. m_cache does not reliably wrap out-of-range targets: `move_to(10, 4)` fails on a 6-wide farm. Use the offset functions to compute wrapped coordinates.
- The defaults rely on a game rule: default values are evaluated on every call, not once at definition as in standard Python. Do not rewrite them to `None` checks.
- The game has no named arguments, so pass `from_x` and `from_y` by position: `move_to(5, 7, x, y)`.
- `from_x` and `from_y` must be where the drone really is. m_cache moves by the difference between the two points, so a stale value lands you on the wrong tile.

### Moving

```python
move_to(5, 7)             # from the drone's current tile
move_to(5, 7, 0, 0)       # you say the drone is at (0, 0): no get_pos_x() and get_pos_y() calls which saves 2 ticks

move_x(3)                 # horizontal only to the target x
move_x(3, 0)              # assumes the drone's current x is 0 so it saves a get_pos call

move_y(6)                 # vertical only to the target y
move_y(6, 0)              # same like move_x(3, 0)
```

`move_to` always travels along x first and then along y, so the path is an L shape. This matters when you use a custom operation, because the operation runs on every tile along that path. To go y first, call `move_y` and then `move_x` yourself.


### Distances

```python
get_axis_distance(1, 7)        # 2 on an 8x8 farm: 1 -> 0 -> 7 is shorter than 6 steps east
get_distance(1, 1, 0, 0)       # 2
get_distance(4, 4)             # distance from the drone to (4, 4)
```

The two functions list their arguments in different orders: `get_axis_distance` takes the start first, `get_distance` takes the target tile first and the start tile second. The result is the same in either direction, so mixing them up does not change the number.

When the gap is exactly half the world on an even-sized farm, both ways around are equally long, and the module goes East or North.

### Offsets

```python
get_x_axis_by_offset(-1, 0)             # 7 on an 8-wide farm (west of x=0 wraps)
get_coordinate_by_offset(2, -3, 7, 1)   # (1, 6): two east, three south from (7, 1)
```

Positive offsets mean East and North, negative offsets mean West and South. The functions only compute the coordinate; they do not move the drone. Offsets use the stored world size, so `request_ws_update()` must have run first.

## Bounded moves in `m`

`m` also has moves that never cross an edge of the farm. `m_cache` does not have them.

| Function | What it does | Logic cost |
| --- | --- | --- |
| `bounded_move_to(to_x, to_y, from_x, from_y)` | Moves along x, then along y, without wrapping | 8 ticks with all arguments, 10 with the defaults |
| `bounded_move_x(to_x, from_x)` | Moves along x only | 4 ticks with all arguments |
| `bounded_move_y(to_y, from_y)` | Moves along y only | 4 ticks with all arguments |

```python
from m import bounded_move_to

bounded_move_to(3, 4)    # no request_ws_update() needed
```

- **They work on every world size.** They never read it, so they need no `request_ws_update()`.
- **The route can be much longer** than `move_to`'s, because it never takes the shortcut across an edge.
- **They run `m`'s custom operation** after every step, like `move_to`.

## Custom operations

A custom operation is code that `move_x`, `move_y` and `move_to` run after every single step, so work happens on each tile the drone passes through.

The operation runs on every tile you arrive on, including the target tile, but not on the tile you start from. By default it does nothing.

To add a custom operation, write it inside `m_cache` itself, following the rules below.

### Rules that keep it free

- Define the operation with `def` inside an `enable_*` function. That makes it a static function, so calling it costs 0 ticks.
- Never assign a function to a variable and call that variable. It would make each call dynamic, at 1 tick per step.
- Switching operations costs 1 tick, which is the `def` itself.
- Write your `enable_*` functions inside `m_cache` itself. They set the module's own `_operation`, so a function defined in your main script cannot replace it.
- Name them `enable_something`, and import each one by name in your main script.

### Template

```python
def enable_my_operation():
    global _operation
    def _operation():
        # your code here
        pass
```

Use it like this, and always switch back so the next `move_to` does not repeat the work:

```python
from m_cache import request_ws_update, move_to, enable_my_operation, enable_no_operation

ws = get_world_size()
request_ws_update(ws)

enable_my_operation()
move_to(x, y, from_x, from_y)   # runs your operation on every step
enable_no_operation()
```

### Example: harvest whatever is ready

```python
def enable_harvest_operation():
    global _operation
    def _operation():
        if can_harvest():
            harvest()
```

### Example: steer an operation with a global

Reading and assigning globals is free, so an operation can change behavior through a variable you set before the moves. Add a small setter next to the operation, because your main script cannot reach the module's private variables directly.

```python
_crop = Entities.Bush

def set_crop(entity):
    global _crop
    _crop = entity

def enable_replant_operation():
    global _operation
    def _operation():
        if can_harvest():
            harvest()
        plant(_crop)
```

Every check inside an operation is paid on every step. When two jobs need different checks, write two small `enable_*` functions rather than one operation that branches on a mode variable.

## Use cases

m_cache pays off when the drone **jumps between scattered tiles**, where the shortest wrap-around route saves whole moves at 200 ticks each.

| Job | Use |
| --- | --- |
| Sweep every tile | Plain `move()` |
| Jump to specific tiles | `move_to` |
| Maze | Your own pathfinding, because m_cache ignores walls |
| Dinosaur hat on | Plain `move()`, because the farm does not wrap while you wear it |

A full sweep needs no util. It works from any starting tile:

```python
for x in range(ws):
    for y in range(ws):
        # work on the tile here
        move(North)
    move(East)
```

The examples below assume `from m_cache import request_ws_update, move_to, move_x, move_y, get_distance`, `ws = get_world_size()` and `request_ws_update(ws)` have already run, and that you have unlocked what they plant.

### Polyculture: plant the companion and come back

A companion is up to 3 moves away, possibly across an edge. Remember where you are, make the round trip, then harvest.

```python
def plant_companion(crop):
    harvest()   # clear whatever is there
    needs_soil = crop == Entities.Carrot
    on_soil = get_ground_type() == Grounds.Soil
    if needs_soil != on_soil:
        till()
    plant(crop)

def serve_companion():
    companion = get_companion()
    if companion == None:
        return
    crop, (cx, cy) = companion
    x = get_pos_x()
    y = get_pos_y()
    move_to(cx, cy, x, y)
    plant_companion(crop)
    move_to(x, y, cx, cy)

plant(Entities.Bush)
serve_companion()
while not can_harvest():
    pass
harvest()
```

### Sunflowers: harvest the most petals first

With at least 10 sunflowers on the farm, harvesting the one with the most petals gives a bonus. Plant with a plain sweep, group the tiles by petal count (7 to 15), then jump between them from the top down.

```python
def plant_sunflowers():
    by_petals = []
    for i in range(16):
        by_petals.append([])
    for i in range(ws):
        for j in range(ws):
            if get_ground_type() != Grounds.Soil:
                till()
            plant(Entities.Sunflower)
            by_petals[measure()].append((get_pos_x(), get_pos_y()))
            move(North)
        move(East)
    return by_petals

def nearest_index(spots, x, y):
    best = 0
    best_d = get_distance(spots[0][0], spots[0][1], x, y)
    for i in range(1, len(spots)):
        d = get_distance(spots[i][0], spots[i][1], x, y)
        if d < best_d:
            best_d = d
            best = i
    return best

def harvest_sunflowers(by_petals):
    x = get_pos_x()
    y = get_pos_y()
    for petals in range(15, 6, -1):
        spots = by_petals[petals]
        while len(spots) > 0:
            tx, ty = spots.pop(nearest_index(spots, x, y))
            move_to(tx, ty, x, y)
            x = tx
            y = ty
            while not can_harvest():
                pass
            harvest()

harvest_sunflowers(plant_sunflowers())
```

Every comparison in `nearest_index` costs ticks too. It helps while the lists are short; if it costs more than the moves it saves, loop over `spots` in order instead.

### Pumpkins: revisit only the unfinished tiles

Some pumpkins die when they finish growing. After one planting sweep, keep a list of unconfirmed tiles and jump only to those.

```python
todo = []
for i in range(ws):
    for j in range(ws):
        if get_ground_type() != Grounds.Soil:
            till()
        plant(Entities.Pumpkin)
        todo.append((get_pos_x(), get_pos_y()))
        move(North)
    move(East)

x = get_pos_x()
y = get_pos_y()
while len(todo) > 0:
    unfinished = []
    for tx, ty in todo:
        move_to(tx, ty, x, y)
        x = tx
        y = ty
        if not can_harvest():
            plant(Entities.Pumpkin)   # replaces a dead one
            unfinished.append((tx, ty))
    todo = unfinished

harvest()
```

### Water on the way to a target

A custom operation turns travel into work. Add this one to `m_cache`, and import it by name along with `enable_no_operation`:

```python
def enable_water_operation():
    global _operation
    def _operation():
        if get_water() < 0.5:
            use_item(Items.Water)
```

Then switch it on only for the trips that need it. It skips the tile you start on.

```python
enable_water_operation()
move_to(3, 4)
enable_no_operation()
```

### Multiple drones: send each one to its column

Each spawned drone gets its own copy of your globals, including the loaded tables and the value of `column` at spawn time. Call `request_ws_update()` once before spawning. Drones cannot report back through globals.

```python
column = 0

def work_column():
    move_to(column, 0)
    for i in range(ws):
        if can_harvest():
            harvest()
        move(North)

for i in range(ws):
    column = i
    if not spawn_drone(work_column):
        work_column()   # no free drone, so do it yourself
```

## Paste-in export

[`tools/export_embedded_m_cache.py`](../tools/export_embedded_m_cache.py) runs on your computer and writes the functions you choose as one block. Paste it at the top of your script, and delete the exported names from your `m` or `m_cache` import.

- **Bounded moves** work on every world size.
- **Everything else** is built for the sizes you give with `-w`, and the block's header tags each function with them. With several sizes, such as `-w 8,16,32`, the block has its own `request_ws_update()` to switch between them.

A `move_to` step costs the same as with the module; the saving is in setup. See [EXPORT.md](EXPORT.md).

## Advanced: tick budget and internals

Each step costs 200 ticks in `move()`, while m_cache's own routing logic costs 6 to 8 ticks per `move_to`, so the savings come from fewer wasted reads and fewer steps, not from shaving the lookup.

### Keeping the tick count down

- Pass `from_x` and `from_y` whenever you already know where the drone is. This saves the position reads.
- Read `get_pos_x()` and `get_pos_y()` once per decision, then reuse the values in `get_distance` and `get_coordinate_by_offset` calls.
- Keep operations small. They run on every step, so each check inside one is paid per tile.
- Keep switching to a minimum: each `enable_*` call costs 1 tick for its `def`, so group moves that share an operation.
- Choose the axis order yourself when it matters: `move_to` goes x first, then y.

### How the move tables work

For each world size there are two tables. The move table is a tuple indexed by the delta between target and current coordinate. Each entry is a tuple of steps, and each step is a pair of directions.

- When the delta is `ws // 2` or smaller, the entry is that many steps of `(East, North)`.
- Otherwise the entry is `ws - delta` steps of `(West, South)`, the shorter way round.
- `move_x` reads the first direction of each pair and `move_y` reads the second.
- Negative deltas use Python's negative indexing: index `-k` is the same slot as `ws - k`, which is exactly the wrap-around.
- The distance table is a tuple of numbers: `distance[d]` is `min(d, ws - d)`, the length of move entry `d`. `get_axis_distance` reads it directly, for either axis.

Example for an 8-wide farm:

| Delta (target minus current) | Slot used | Moves |
| --- | --- | --- |
| 0 | 0 | none |
| 3 | 3 | 3 East |
| 4 | 4 | 4 East (a tie goes East or North) |
| 5 | 5 | 3 West |
| 7 | 7 | 1 West |
| -3 | 5 | 3 West |
| -7 | 1 | 1 East |

Every step reuses the same shared direction pair, `(East, North)` or `(West, South)`, so nothing is built per step.

### Loading and caching

`request_ws_update()` asks `m_cache_presets` for both tables through `load_world_policy_preset(ws)`, which returns `(delta_moves, distances)`. The first request for each size builds that size's tables, and the pair is stored. Later requests return the stored pair.

The loader is a single function. It narrows down the size with `if`/`else` (32 is tested first), and each branch writes its tables out as tuple literals, so only the branch for your size runs.

The tables are built from shared runs of steps: `_ne3` is three `(East, North)` pairs and `_sw3` is three `(West, South)` pairs. Sizes up to 17 only need runs of up to 8 steps, so only those are built at import. Sizes 18 to 32 build the longer runs, 9 to 16 steps, when they are loaded.

Sizes 3 to 32 have embedded tables. Other values are not checked and give wrong tables.

### Writing your own inline loops

The pair layout lets you merge both axes into a single loop when both deltas are equal, which walks a diagonal staircase with one lookup.

```python
from m_cache_presets import load_world_policy_preset

moves, distances = load_world_policy_preset(ws)

# Diagonal: the same delta on both axes
for dx, dy in moves[d]:
    move(dx)
    move(dy)

# One axis with your own per-step code
for dx, _ in moves[to_x - from_x]:
    move(dx)
    # custom code here
```

### Generating tables at run time

`compute_world_policy_presets(ws)` in `m_cache_presets_compute` builds the same pair with loops, from two small component tables, as lists instead of tuples. It is how the embedded presets were produced. `m_cache` does not import it, so it costs nothing unless you import it yourself.

```python
from m_cache_presets_compute import compute_world_policy_presets

delta_moves, distances = compute_world_policy_presets(get_world_size())
```

It shares its cache with `load_world_policy_preset()`, so whichever runs first for a size decides what both return. To check the embedded tables against computed ones, remove the size from `_universal_delta_moves_dict` between the two calls. The component tables hold up to 16 steps per direction, so a farm larger than 32 needs them extended along with the embedded tables.

## Troubleshooting and FAQ

Most problems come from a handful of causes, listed here with their fixes.

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Import error naming `m_cache_presets` | The second file has a different name | Name it exactly `m_cache_presets` |
| Moves go wrong, error messages, odd distances | `request_ws_update()` never ran, or the world size changed since | Call `request_ws_update(get_world_size())` first, and again after any size change |
| Nonsense results after `request_ws_update(ws)` | `ws` is outside 3 to 32. The value is not checked: below 3 loads size 3's tables, above 32 loads size 31's | Use sizes 3 to 32 |
| Drone stops short or goes the wrong way in a maze or with the dinosaur hat | m_cache assumes an open, wrapping farm and does not check what `move()` returns | Use plain `move()` there |
| List index error during a move | A coordinate is outside `0` to `ws - 1`, or the world size is out of date | Check the target, and call `request_ws_update()` after size changes |
| Drone ends on the wrong tile | `from_x` or `from_y` is out of date | Update them after every move, or leave them out |
| Custom operation never runs | The `enable_*` function is not in `m_cache`, or it was not called before the move | Define it in `m_cache` and call it right before `move_to` |
| Operation keeps running on later moves | It was never switched off | Call `enable_no_operation()` after the moves |
| Operation skipped the first tile | Operations run on arrival tiles only | Handle the starting tile yourself |
| More ticks than expected | The operation is stored in a variable, or positions are read on every call | Define it with `def` inside `enable_*`, and pass `from_x` and `from_y` |
| `move_to(...)` of zero distance does nothing | There are no steps to take, so no operation runs | Expected behavior |

### FAQ

| Question | Answer |
| --- | --- |
| When will this become outdated? | When the game gets non-square fields. The direction logic depends on the properties of a square. |
| Was AI used to build it? | Yes. AI generated the embedded presets, because I'm too lazy to write a program to do that. |
| Do I import `m_cache_presets` myself? | No. Import `m_cache`; it loads its dependency. |
| Which world sizes work? | Anything from 3 to 32, on square fields. |
| I found an issue or have a suggestion. | DM me on Discord: pemadugt99k. Be respectful! |
