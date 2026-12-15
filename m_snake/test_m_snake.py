# =====================================================================
#				  Correctness test for the Snake utils
# =====================================================================
# Run this in the game. It doesn't move the drone.
# Prints every failure, then a final PASS / FAIL line.
# For every world size, set SIZES = range(33) (takes much longer).

from m_snake import *

SIZES = (0, 1, 2, 3, 4, 6, 8, 12, 16, 22, 32)
PAIRS = (
	(North, East), (North, West), (South, East), (South, West),
	(East, North), (East, South), (West, North), (West, South)
)
OPPOSITE = {North: South, South: North, East: West, West: East}
STEP_X = {North: 0, South: 0, East: 1, West: -1}
STEP_Y = {North: 1, South: -1, East: 0, West: 0}

checks = 0
failures = 0

def check(passed, name, main_dir, next_line_dir, ws):
	global checks
	global failures
	checks += 1
	if not passed:
		failures += 1
		quick_print("FAIL", name, main_dir, next_line_dir, ws)

def same(path_a, path_b):
	if len(path_a) != len(path_b):
		return False
	for i in range(len(path_a)):
		if path_a[i] != path_b[i]:
			return False
	return True

def expand_runs(runs):
	path = list()
	for d, count in runs:
		for _ in range(count):
			path.append(d)
	return path

# True if the path takes ws*ws - 1 steps and visits every tile.
def visits_all(path, ws):
	if ws == 0:
		return len(path) == 0
	if len(path) != ws * ws - 1:
		return False
	seen = set()
	x = 0
	y = 0
	seen.add((x, y))
	for d in path:
		x = (x + STEP_X[d]) % ws
		y = (y + STEP_Y[d]) % ws
		seen.add((x, y))
	return len(seen) == ws * ws

# The tile the drone ends on after walking the path from (0, 0).
def end_tile(path, ws):
	x = 0
	y = 0
	for d in path:
		x = (x + STEP_X[d]) % ws
		y = (y + STEP_Y[d]) % ws
	return (x, y)

# True if the lines of the scan, plus one tile on each side, reach every tile.
def scan_reaches_all(scan, ws):
	seen = set()
	x = 0
	y = 0
	on_line = True
	for entry in scan:
		d = entry[0]
		for i in range(entry[1] + 1):
			if i > 0:
				x = (x + STEP_X[d]) % ws
				y = (y + STEP_Y[d]) % ws
			if on_line:
				left = entry[2]
				right = entry[4]
				seen.add((x, y))
				seen.add(((x + STEP_X[left]) % ws, (y + STEP_Y[left]) % ws))
				seen.add(((x + STEP_X[right]) % ws, (y + STEP_Y[right]) % ws))
		on_line = not on_line
	return len(seen) == ws * ws

for ws in SIZES:
	for main_dir, next_line_dir in PAIRS:
		raw = compute_raw_snake_preset(ws, main_dir, next_line_dir)
		flat = get_snake_preset(main_dir, next_line_dir, ws)
		runs = compute_snake_preset(ws, main_dir, next_line_dir)
		scan = get_snake_scan(ws, main_dir, next_line_dir)
		
		check(visits_all(raw, ws), "raw coverage", main_dir, next_line_dir, ws)
		if ws < 3:
			check(len(flat) == 0, "flat empty below size 3", main_dir, next_line_dir, ws)
		else:
			check(same(flat, raw), "flat == raw", main_dir, next_line_dir, ws)
		check(same(expand_runs(runs), raw), "runs == raw", main_dir, next_line_dir, ws)
		check(scan_reaches_all(scan, ws), "scan coverage", main_dir, next_line_dir, ws)
		
		if ws >= 3:
			# Getting back to the start: walk home, or sweep the opposite way.
			if ws % 2 == 0:
				way_home = (next_line_dir,)
			else:
				way_home = (next_line_dir, main_dir)
			x, y = end_tile(list(raw) + list(way_home), ws)
			check(x == 0 and y == 0, "way home", main_dir, next_line_dir, ws)
			back = compute_raw_snake_preset(ws, OPPOSITE[main_dir], OPPOSITE[next_line_dir])
			x, y = end_tile(list(raw) + list(back), ws)
			check(x == 0 and y == 0, "ping-pong", main_dir, next_line_dir, ws)
		
		check(same(get_snake_preset(main_dir, next_line_dir, ws), flat), "flat cached", main_dir, next_line_dir, ws)
		check(len(compute_snake_preset(ws, main_dir, next_line_dir)) == len(runs), "runs cached", main_dir, next_line_dir, ws)
		check(len(get_snake_scan(ws, main_dir, next_line_dir)) == len(scan), "scan cached", main_dir, next_line_dir, ws)
	quick_print("checked size", ws)

if failures == 0:
	quick_print("PASS", checks, "checks")
else:
	quick_print("FAIL", failures, "of", checks, "checks")
