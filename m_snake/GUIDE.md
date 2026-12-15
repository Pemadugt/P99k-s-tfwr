# Snake utils guide

## Setup

1. In the game, create two code files named exactly `m_snake` and `m_snake_presets`.
2. Paste in the matching code. `m_snake_presets` is large (about 313 KB). If you never call `get_snake_preset`, you can leave it out.
3. Import `m_snake` in your script:

```python
from m_snake import *
```

## How a snake path works

The drone walks a full line in `main_dir`, steps once in `next_line_dir`, walks back, and repeats. The two directions must be perpendicular, which gives 8 possible pairs.

A path has `ws * ws - 1` moves, one fewer than there are tiles. So call your action before each move, and once more after the loop:

```python
for d in path:
    action()
    move(d)
action()
```

The field wraps around, so the path covers every tile from any starting tile.

### Where the drone ends up

| World size | To get back to the starting tile |
| --- | --- |
| Even | `move(next_line_dir)` |
| Odd | `move(next_line_dir)`, then `move(main_dir)` |

You don't need to go back before sweeping again. See [Getting back to the starting tile](#getting-back-to-the-starting-tile) for the code, and for a way to skip the walk home entirely.

## Your action

Define it once with `def`:

```python
def action():
    if can_harvest():
        harvest()
```

## `get_snake_preset(main_dir, next_line_dir, ws)`

Returns a flat tuple from the embedded presets. `ws` defaults to the current world size.

```python
for d in get_snake_preset(North, East):
    action()
    move(d)
action()
```

- Sizes 3 to 32, the sizes the game allows. Sizes 0, 1 and 2 give an empty tuple.
- The first call imports `m_snake_presets` (inside the function, so nothing is loaded before then). The first request for each preset builds it, and later requests reuse it.
- Every call afterwards costs about 1 extra tick for the "already imported" check.
- The function that does the work is `get_computed_snake_presets` in `m_snake_presets`. `m_snake` keeps the name `get_snake_preset`, so your scripts don't change.
- A pair that isn't perpendicular returns `None` for sizes 2 and up.

## `compute_raw_snake_preset(ws, main_dir, next_line_dir)`

Builds the same path as a new list on every call. Use it when you want to change the list.

```python
path = compute_raw_snake_preset(get_world_size(), North, East)
for d in path:
    action()
    move(d)
action()
```

Its cost grows with `ws * ws`.

## `compute_snake_preset(ws, initilal_direction, next_line_dir)`

Returns the path as `(direction, count)` pairs.

```python
for d, count in compute_snake_preset(get_world_size(), North, East):
    for _ in range(count):
        action()
        move(d)
action()
```

## `get_snake_scan(ws, initilal_direction, next_line_dir)`

Walks lines 3 tiles apart. It only helps if your action can deal with a side tile without standing on it, such as reading it with `measure(direction)`. Actions like `harvest()`, `till()` and `plant()` work on the tile under the drone, so use a full path for those.

Each entry has 7 items:

```text
(direction, count, left_dir, left_incre, right_dir, right_incre, axis)
```

`left_incre` and `right_incre` are the coordinate change of that side tile on `axis` (`"x"` or `"y"`).

Take the two side directions from the first entry and keep them:

```python
scan = get_snake_scan(get_world_size(), North, East)
left = scan[0][2]
right = scan[0][4]

def action():
    here = measure()
    on_left = measure(left)
    on_right = measure(right)
    # use the three values

for entry in scan:
    for _ in range(entry[1]):
        action()
        move(entry[0])
action()
```

> **Don't switch sides per entry.** The last tile of a line is handled while the next entry is active. Using that entry's sides there misses one tile at some sizes, such as 6 and 12.

The side tiles wrap around the field, and some tiles are read more than once.

## Examples

### Getting back to the starting tile

A path has `ws * ws - 1` moves, so it ends on the tile just before the start. The field wraps around, which makes that tile one step away on each axis it's short of.

**Walk home after one sweep.** Even sizes are one step short on the next-line axis. Odd sizes are one step short on both axes. Choose the way home once, outside the loop:

```python
from m_snake import *

ws = get_world_size()
main_dir = North
next_line_dir = East
sweep = get_snake_preset(main_dir, next_line_dir, ws)

if ws % 2 == 0:
    way_home = (next_line_dir,)
else:
    way_home = (next_line_dir, main_dir)

for d in sweep:
    action()
    move(d)
action()

for d in way_home:
    move(d)
```

**Ping-pong, with no walk home at all.** After a sweep in `(main_dir, next_line_dir)`, a sweep in the opposite directions ends on the starting tile, for every size from 3 to 32 and all 8 direction pairs. Keep both paths and alternate:

```python
from m_snake import *

forward = get_snake_preset(North, East)
back = get_snake_preset(South, West)

while True:
    for d in forward:
        action()
        move(d)
    for d in back:
        action()
        move(d)
```

There's no `action()` after each loop. Each sweep ends on the tile the next one starts from, and the next sweep's first `action()` already covers it, so no tile is acted on twice in a row. Over one forward-and-back cycle, every tile gets two `action()` calls except the two turnaround tiles, the starting tile and the far end of the forward sweep, which get one.

**From anywhere.** If the drone has been moved off its route, `move_to(0, 0)` from `m_cache` takes the shortest way, which is one step from the end tile on even sizes and two on odd sizes.

### Finding dead pumpkins with the scan

Dead pumpkins stop a pumpkin field from merging into a giant pumpkin, and they have to be replanted. A drone standing on a tile can see it, but `measure(direction)` also reads the neighbouring tile, so `get_snake_scan` can check the whole field while walking only about a third of it. The benchmark measured 74,285 ticks for a size-32 scan against 204,601 for a full sweep, before the cost of the `measure()` calls, about 1,100 of them at size 32.

Community posts say `measure()` returns a number for a live pumpkin and `None` for a dead one. It also returns `None` for an empty tile, which is fine here, since you replant both. This hasn't been checked against the current game version, so try it on a few tiles first.

```python
from m_snake import *
from m_cache import *

ws = get_world_size()
request_ws_update(ws)

# Take the sides from the first entry and keep them for the whole scan.
scan = get_snake_scan(ws, North, East)
_, _, left, left_incre, right, right_incre, _ = scan[0]

dead = set()

def look():
    if measure() == None:
        dead.add((get_pos_x(), get_pos_y()))
    if measure(left) == None:
        dead.add(((get_pos_x() + left_incre) % ws, get_pos_y()))
    if measure(right) == None:
        dead.add(((get_pos_x() + right_incre) % ws, get_pos_y()))

# 1. Scan the field.
for direction, count, _, _, _, _, _ in scan:
    for _ in range(count):
        look()
        move(direction)
look()

# 2. Replant what was found.
x_from = get_pos_x()
y_from = get_pos_y()
for x, y in dead:
    move_to(x, y, x_from, y_from)
    plant(Entities.Pumpkin)
    x_from, y_from = x, y
```

Why it's written this way:

- **Static `look()`:** it's defined with `def` at the top level, so calling it costs nothing, and it reads the globals `left`, `right` and `dead` for free.
- **Unpacking:** one line takes the two sides from the first entry, and the loop unpacks each entry into `direction` and `count`.
- **A set:** the scan reads some tiles more than once, such as the ones the drone crosses between lines. A set keeps each dead tile once, so none is replanted twice.
- **Position reads only when needed:** `get_pos_x()` and `get_pos_y()` run only for a tile that is dead. The `% ws` wraps a neighbour past the edge back onto the field.
- **Passing the start tile to `move_to`:** `x_from` and `y_from` track where the drone is, which saves the two position reads `move_to` would do itself.
- **The sides are on the x axis** because this scan's lines run North, so `left` is West and `right` is East. For lines that run East or West, the sides are on y: add `left_incre` and `right_incre` to `get_pos_y()` instead, and keep `get_pos_x()` as it is. The last item of each scan entry names the axis.

A set has no useful order, so the drone may cross the field several times. For a long list, go to the nearest dead tile each time, using `get_distance` from `m_cache`.

## Speed and Power

Both make the drone run faster in real time. Your code still uses the same number of ticks, so the comparisons in [BENCHMARK.md](BENCHMARK.md) still apply.

- **`Unlocks.Speed`:** each upgrade multiplies execution speed by 1.5.
- **`Items.Power`:** while you have any, the drone runs twice as fast. You get it by harvesting sunflowers.

Without either, the game runs 400 ticks per second ([Execution Details](https://thefarmerwasreplaced.wiki.gg/wiki/Execution_Details)).

Estimated time to walk a size-32 field, not counting your action (computed from those rates, **not measured**):

| Speed upgrades | Flat path | Flat path with Power | Scan | Scan with Power |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 511.5 s | 255.8 s | 185.7 s | 92.9 s |
| 1 | 341.0 s | 170.5 s | 123.8 s | 61.9 s |
| 2 | 227.3 s | 113.7 s | 82.5 s | 41.3 s |
| 3 | 151.6 s | 75.8 s | 55.0 s | 27.5 s |
| 4 | 101.0 s | 50.5 s | 36.7 s | 18.3 s |
| 5 | 67.4 s | 33.7 s | 24.5 s | 12.2 s |

### Power use

Power drains at 1 per 30 actions, or 6000 ticks ([Sunflowers](https://thefarmerwasreplaced.wiki.gg/wiki/Sunflowers), [Execution Details](https://thefarmerwasreplaced.wiki.gg/wiki/Execution_Details)). As an estimate for size 32:

- A flat sweep with no action uses about 34 Power.
- Harvesting every tile roughly doubles the ticks, so about 68 Power.
- A scan with no action uses about 12 Power.

Check what you have before a long run:

```python
quick_print(num_items(Items.Power))
quick_print(num_unlocked(Unlocks.Speed))
```

## Names that `m_snake_presets` defines

To keep the file small, `m_snake_presets` stores directions as the short names `n`, `s`, `e` and `w` (North, South, East, West). If your script uses those names for its own variables and the game shares globals between files, check that they don't collide. The collision can only happen after the first `get_snake_preset` call, since that is when the file loads.

## Using multiple drones

Call `get_snake_preset` **before** spawning, so the import and the path are ready and each new drone gets a copy instead of paying for them again. Cached paths shouldn't be modified.

## Troubleshooting

| Problem | Likely cause |
| --- | --- |
| Import error on the first `get_snake_preset` call | `m_snake_presets` is missing or isn't named exactly that |
| Loop fails on `None` | The two directions aren't perpendicular |
| Error for a size above 32 | The embedded presets stop at 32 |
| One tile is skipped | The `action()` after the loop is missing |
| Side tiles are missed in a scan | The side directions are switched per entry |

## Testing

Run `test_m_snake` in the game. It doesn't move the drone and should end with `PASS 744 checks`. It also checks both ways of getting back to the starting tile. It checks sizes 0, 1, 2, 3, 4, 6, 8, 12, 16, 22 and 32; set `SIZES = range(33)` to check all of them.
