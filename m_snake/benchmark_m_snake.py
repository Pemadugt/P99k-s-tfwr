# =====================================================================
#					  Benchmark for the Snake utils
# =====================================================================
# Run this on its own, in a fresh program execution, so that the first
# loads are really cold. It changes the world size, which clears the farm.
# Copy every printed line back for BENCHMARK.md.
#
# m_snake imports m_snake_presets lazily, so this file must not import it
# before the cold measurement. The first timed call below pays for the import,
# the loader setup and the first preset.
#
# Columns of each RESULT line:
#	size, method, first_get, second_get, loop, sweep
#	-> first_get  : ticks to obtain the path the first time.
#	-> second_get : ticks to obtain it again (cached, or rebuilt for raw).
#	-> loop       : ticks to walk the path calling action() and a step that
#					doesn't move, so only the logic is counted.
#	-> sweep      : the same walk with real moves.
# "plain" is two nested loops with no stored path, so it has no get cost.
# "flat" goes through m_snake.get_snake_preset(), so its get cost includes the
# wrapper's check. The cold start uses (South, West, 3), a preset the rows
# below don't ask for, so their first_get stays a first load.

from m_snake import *

SIZES = (3, 4, 6, 8, 12, 16, 22, 32)

# action() and step() are static functions, so calling them costs 0 ticks.
def action():
	return

def enable_fake_step():
	global step
	def step(d):
		return

def enable_real_step():
	global step
	def step(d):
		move(d)

# =====================================================================
#								 SWEEPS
# =====================================================================
def sweep_list(path):
	for d in path:
		action()
		step(d)
	action()

def sweep_runs(runs):
	for d, count in runs:
		for _ in range(count):
			action()
			step(d)
	action()

def sweep_scan(scan):
	for entry in scan:
		d = entry[0]
		for _ in range(entry[1]):
			action()
			step(d)
	action()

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

# =====================================================================
#								 TIMING
# =====================================================================
# Ticks taken by the measuring lines themselves, subtracted from results.
start = get_tick_count()
overhead = get_tick_count() - start
quick_print("measurement overhead:", overhead)

quick_print("Items.Power:", num_items(Items.Power))
quick_print("Unlocks.Speed:", num_unlocked(Unlocks.Speed))

# Cold start: the first get_snake_preset() call of the run, which includes
# importing m_snake_presets, defining the loaders and loading this preset.
start = get_tick_count()
path = get_snake_preset(South, West, 3)
quick_print("cold first get_snake_preset (import + loaders + load):", get_tick_count() - start - overhead)

start = get_tick_count()
path = get_snake_preset(South, West, 3)
quick_print("same call again (cached):", get_tick_count() - start - overhead)

# Isolate the loader setup now that the module is imported. This redefines
# the loaders but keeps the presets already cached.
from m_snake_presets import load_snake_loaders
from m_snake_presets import get_computed_snake_presets

start = get_tick_count()
load_snake_loaders()
quick_print("load_snake_loaders (once per run):", get_tick_count() - start - overhead)

start = get_tick_count()
path = get_computed_snake_presets(South, West, 3)
quick_print("get_computed_snake_presets cached, no wrapper:", get_tick_count() - start - overhead)

def report(ws, name, first_get, second_get, loop, sweep):
	quick_print("RESULT", ws, name, first_get, second_get, loop, sweep)

for ws in SIZES:
	set_world_size(ws)
	
	# Flat embedded preset
	start = get_tick_count()
	path = get_snake_preset(North, East, ws)
	first_get = get_tick_count() - start - overhead
	start = get_tick_count()
	path = get_snake_preset(North, East, ws)
	second_get = get_tick_count() - start - overhead
	enable_fake_step()
	start = get_tick_count()
	sweep_list(path)
	loop = get_tick_count() - start - overhead
	enable_real_step()
	start = get_tick_count()
	sweep_list(path)
	report(ws, "flat", first_get, second_get, loop, get_tick_count() - start - overhead)
	
	# Freshly computed list
	start = get_tick_count()
	path = compute_raw_snake_preset(ws, North, East)
	first_get = get_tick_count() - start - overhead
	start = get_tick_count()
	path = compute_raw_snake_preset(ws, North, East)
	second_get = get_tick_count() - start - overhead
	enable_fake_step()
	start = get_tick_count()
	sweep_list(path)
	loop = get_tick_count() - start - overhead
	enable_real_step()
	start = get_tick_count()
	sweep_list(path)
	report(ws, "raw", first_get, second_get, loop, get_tick_count() - start - overhead)
	
	# Run-length pairs
	start = get_tick_count()
	runs = compute_snake_preset(ws, North, East)
	first_get = get_tick_count() - start - overhead
	start = get_tick_count()
	runs = compute_snake_preset(ws, North, East)
	second_get = get_tick_count() - start - overhead
	enable_fake_step()
	start = get_tick_count()
	sweep_runs(runs)
	loop = get_tick_count() - start - overhead
	enable_real_step()
	start = get_tick_count()
	sweep_runs(runs)
	report(ws, "runs", first_get, second_get, loop, get_tick_count() - start - overhead)
	
	# Plain nested loops
	enable_fake_step()
	start = get_tick_count()
	sweep_plain(ws)
	loop = get_tick_count() - start - overhead
	enable_real_step()
	start = get_tick_count()
	sweep_plain(ws)
	report(ws, "plain", 0, 0, loop, get_tick_count() - start - overhead)
	
	# 3-wide scan (a different, shorter path)
	start = get_tick_count()
	scan = get_snake_scan(ws, North, East)
	first_get = get_tick_count() - start - overhead
	start = get_tick_count()
	scan = get_snake_scan(ws, North, East)
	second_get = get_tick_count() - start - overhead
	enable_fake_step()
	start = get_tick_count()
	sweep_scan(scan)
	loop = get_tick_count() - start - overhead
	enable_real_step()
	start = get_tick_count()
	sweep_scan(scan)
	report(ws, "scan", first_get, second_get, loop, get_tick_count() - start - overhead)

# The slowest branch of a loader: the last direction pair.
start = get_tick_count()
path = get_snake_preset(West, South, 32)
quick_print("flat first_get (West, South, 32):", get_tick_count() - start - overhead)

set_world_size(0)	# back to the full farm
quick_print("done")
