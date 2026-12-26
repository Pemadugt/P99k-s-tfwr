# 0. Import cost: m_cache pulls in m_cache_presets, which builds its shared step runs.
start = get_tick_count()
from m_cache import *
import_ticks = get_tick_count() - start
quick_print("m_cache import:", import_ticks)

from m_cache_presets import load_world_policy_preset
from m_cache_presets import _universal_delta_moves_dict
from m_cache_presets_compute import _load_computing_components
from m_cache_presets_compute import compute_world_policy_presets

ws = get_world_size()
half = ws // 2
far = ws - 1
REPEATS = 20

# 1. Actual first-use setup. Keep this as the first timed operation.
start = get_tick_count()
request_ws_update(ws)
cold_request_ticks = get_tick_count() - start
quick_print("m_cache first request_ws_update:", cold_request_ticks)

# 2. Isolate the prebuilt preset stages.
# The pop() empties this size's cache entry, so the loader builds it again.
_universal_delta_moves_dict.pop(ws)
start = get_tick_count()
loaded_preset = load_world_policy_preset(ws)
prebuilt_preset_ticks = get_tick_count() - start
quick_print("prebuilt preset first load for this ws:", prebuilt_preset_ticks)

start = get_tick_count()
loaded_preset_again = load_world_policy_preset(ws)
prebuilt_cache_hit_ticks = get_tick_count() - start
quick_print("same prebuilt preset cached lookup:", prebuilt_cache_hit_ticks)

# 3. Measure the alternative compute path. It is not used by the normal
# request_ws_update() path. The component setup and first table build are
# measured separately; the second call measures the dictionary-cache hit.
start = get_tick_count()
_load_computing_components()
compute_components_ticks = get_tick_count() - start
quick_print("_load_computing_components:", compute_components_ticks)

# Empty the shared cache again, or this would only measure a cache hit.
_universal_delta_moves_dict.pop(ws)
start = get_tick_count()
computed_preset = compute_world_policy_presets(ws)
compute_build_ticks = get_tick_count() - start
quick_print("compute_world_policy_presets first build:", compute_build_ticks)

start = get_tick_count()
computed_preset_again = compute_world_policy_presets(ws)
compute_cache_hit_ticks = get_tick_count() - start
quick_print("compute_world_policy_presets cached lookup:", compute_cache_hit_ticks)

# Restore m_cache's local table after the direct preset tests.
request_ws_update(ws)

# 4. Plain, non-caching m movement utility.
# Names are prefixed with plain_ so they do not overwrite m_cache functions.
_plain_ws = ws
_plain_half = half

def plain_enable_no_operation():
    global _plain_operation
    def _plain_operation():
        return

plain_enable_no_operation()

def plain_request_ws_update(new_ws):
    global _plain_ws
    global _plain_half
    _plain_ws = new_ws
    _plain_half = _plain_ws // 2
    return _plain_half

def plain_move_to_axis(current, target, positive_dir, negative_dir):
    delta = (target - current) % _plain_ws
    if delta <= _plain_half:
        for i in range(delta):
            _plain_operation()
            move(positive_dir)
    else:
        for i in range(_plain_ws, delta, -1):
            _plain_operation()
            move(negative_dir)

def plain_move_to(to_x, to_y, from_x, from_y):
    plain_move_to_axis(from_x, to_x, East, West)
    plain_move_to_axis(from_y, to_y, North, South)

def plain_get_axis_distance(from_a, to_b):
    delta = (from_a - to_b) % _plain_ws
    if delta <= _plain_half:
        return delta
    else:
        return _plain_ws - delta

def plain_get_distance(x_tile2, y_tile2, x_tile1, y_tile1):
    x_dist = plain_get_axis_distance(x_tile1, x_tile2)
    y_dist = plain_get_axis_distance(y_tile1, y_tile2)
    return x_dist + y_dist

def plain_get_x_axis_by_offset(offset, from_x):
    return (from_x + offset) % _plain_ws

def plain_get_y_axis_by_offset(offset, from_y):
    return (from_y + offset) % _plain_ws

def plain_get_coordinate_by_offset(offset_x, offset_y, from_x, from_y):
    offsetted_x = plain_get_x_axis_by_offset(offset_x, from_x)
    offsetted_y = plain_get_y_axis_by_offset(offset_y, from_y)
    return offsetted_x, offsetted_y

start = get_tick_count()
plain_request_ws_update(ws)
plain_setup_ticks = get_tick_count() - start
quick_print("plain m request_ws_update:", plain_setup_ticks)

# 5. Compare distance and offset helpers with every argument supplied.
CALLS = 100

start = get_tick_count()
for i in range(CALLS):
    axis_distance = get_axis_distance(0, far)
m_cache_axis_distance_total = get_tick_count() - start
quick_print("m_cache get_axis_distance avg:", m_cache_axis_distance_total / CALLS)

start = get_tick_count()
for i in range(CALLS):
    axis_distance = plain_get_axis_distance(0, far)
plain_axis_distance_total = get_tick_count() - start
quick_print("plain m get_axis_distance avg:", plain_axis_distance_total / CALLS)

start = get_tick_count()
for i in range(CALLS):
    distance = get_distance(far, far, 0, 0)
m_cache_distance_total = get_tick_count() - start
quick_print("m_cache get_distance avg:", m_cache_distance_total / CALLS)

start = get_tick_count()
for i in range(CALLS):
    distance = plain_get_distance(far, far, 0, 0)
plain_distance_total = get_tick_count() - start
quick_print("plain m get_distance avg:", plain_distance_total / CALLS)

start = get_tick_count()
for i in range(CALLS):
    offset_coords = get_coordinate_by_offset(3, -2, 0, far)
m_cache_offset_total = get_tick_count() - start
quick_print("m_cache get_coordinate_by_offset avg:", m_cache_offset_total / CALLS)

start = get_tick_count()
for i in range(CALLS):
    offset_coords = plain_get_coordinate_by_offset(3, -2, 0, far)
plain_offset_total = get_tick_count() - start
quick_print("plain m get_coordinate_by_offset avg:", plain_offset_total / CALLS)

# 6. One-way corner trip, matching the original README test.
move_to(0, 0)
start = get_tick_count()
move_to(far, far, 0, 0)
m_cache_corner_ticks = get_tick_count() - start
quick_print("m_cache corner trip:", m_cache_corner_ticks)

move_to(0, 0)
start = get_tick_count()
plain_move_to(far, far, 0, 0)
plain_m_corner_ticks = get_tick_count() - start
quick_print("plain m corner trip:", plain_m_corner_ticks)

# Non-wrapping reference from the original README.
def naive_move_to(x, y):
    while get_pos_x() < x:
        move(East)
    while get_pos_x() > x:
        move(West)
    while get_pos_y() < y:
        move(North)
    while get_pos_y() > y:
        move(South)

move_to(0, 0)
start = get_tick_count()
naive_move_to(far, far)
while_corner_ticks = get_tick_count() - start
quick_print("while loops corner trip:", while_corner_ticks)

# 7. Repeated zero-distance calls: no move() ticks are involved.
move_to(0, 0)
start = get_tick_count()
for i in range(REPEATS):
    move_to(0, 0, 0, 0)
m_cache_zero_total = get_tick_count() - start
quick_print("m_cache zero-distance avg per call:", m_cache_zero_total / REPEATS)

start = get_tick_count()
for i in range(REPEATS):
    plain_move_to(0, 0, 0, 0)
plain_m_zero_total = get_tick_count() - start
quick_print("plain m zero-distance avg per call:", plain_m_zero_total / REPEATS)

# 8. Repeated corner round trips. Each one-way corner leg uses two moves.
start = get_tick_count()
for i in range(REPEATS):
    move_to(far, far, 0, 0)
    move_to(0, 0, far, far)
m_cache_roundtrip_total = get_tick_count() - start
quick_print("m_cache corner round-trip avg per leg:", m_cache_roundtrip_total / (REPEATS * 2))
quick_print("m_cache corner logic avg per leg:", (m_cache_roundtrip_total - REPEATS * 4 * 200) / (REPEATS * 2))

start = get_tick_count()
for i in range(REPEATS):
    plain_move_to(far, far, 0, 0)
    plain_move_to(0, 0, far, far)
plain_m_roundtrip_total = get_tick_count() - start
quick_print("plain m corner round-trip avg per leg:", plain_m_roundtrip_total / (REPEATS * 2))
quick_print("plain m corner logic avg per leg:", (plain_m_roundtrip_total - REPEATS * 4 * 200) / (REPEATS * 2))

quick_print("Benchmark world size:", ws)
quick_print("Repeat count:", REPEATS)
