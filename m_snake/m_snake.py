# =====================================================================
#				  Pemadugt99k's Snake utils
# =====================================================================
# Description:
# 	Snake paths over a ws x ws field, in the shapes you'd probably need:
#   flat direction lists, run-length pairs and a 3-wide scan.
#   
# Features:
#	-> get_snake_preset(main_dir, next_line_dir, ws)         : Embedded flat tuple, cached. Loads m_snake_presets on first call. Sizes 0-2 give ().
#	-> compute_raw_snake_preset(ws, main_dir, next_line_dir) : Same path as a list, computed freshly every call.
#	-> compute_snake_preset(ws, initilal_direction, next_line_dir) : (direction, count) pairs, cached.
#	-> get_snake_scan(ws, initilal_direction, next_line_dir)       : 3 lines at a time, cached.
#
# Note:
#	-> main_dir/initilal_direction and next_line_dir must be perpendicular.
#	-> Every path starts from the tile the drone is on (the field wraps around).
#	-> Cached results are shared between calls, so don't modify them.

# Dependency
# m_snake_presets is not imported here. get_snake_preset() imports it on its
# first call, so it costs nothing until you ask for an embedded preset.

# Module local-Cache
_presets_isimported = False
_snake_runs = dict()
_snake_scans = dict()

_opposite = {
	North: South,
	South: North,
	East:  West,
	West:  East
}

# Dir: (Left hand, incre1, Right hand, incre2, two_sides_axis)
_two_sides = {
	North: (West, -1, East, 1, "x"),
	South: (East, 1, West, -1, "x"),
	East:  (North, 1, South, -1, "y"),
	West:  (South, -1, North, 1, "y")
}

# =====================================================================
#							 FLAT SNAKE PATH
# =====================================================================
# get_snake_preset() returns the embedded flat tuple from m_snake_presets,
# which it imports the first time it's called:
#	for d in get_snake_preset(North, East):
#		action()
#		move(d)
#	action()
#
# Costs 1 tick for the check, plus the cached lookup in m_snake_presets.
# The first call also pays for the import and the preset loading.
def get_snake_preset(main_dir, next_line_dir, for_world_size=get_world_size()):
	global get_computed_snake_presets
	global _presets_isimported
	if not _presets_isimported:
		from m_snake_presets import get_computed_snake_presets
		_presets_isimported = True
	return get_computed_snake_presets(main_dir, next_line_dir, for_world_size)

# compute_raw_snake_preset() builds a new list on every call, so it's
# yours to modify. Its cost grows with ws * ws.
def compute_raw_snake_preset(ws, main_dir, next_line_dir):
	preset = list()
	edge = ws-1
	
	for j in range(ws):
		for _ in range(edge):
			preset.append(main_dir)
		if j < edge:
			preset.append(next_line_dir)
		main_dir = _opposite[main_dir]
		
	return preset

# =====================================================================
#							RUN-LENGTH SNAKE PATH
# =====================================================================
# The same path as (direction, count) pairs:
#	for d, count in compute_snake_preset(ws, North, East):
#		for _ in range(count):
#			action()
#			move(d)
#	action()
def compute_snake_preset(ws, initilal_direction, next_line_dir):
	key = (ws, initilal_direction, next_line_dir)
	if key in _snake_runs:
		return _snake_runs[key]

	preset = list()
	direction = initilal_direction
	edge = ws-1
	
	for j in range(ws):
		preset.append((direction, edge))
		if j < edge:
			preset.append((next_line_dir, 1))
		direction = _opposite[direction]
		
	_snake_runs[key] = preset
	return preset

# =====================================================================
#							   3-WIDE SCAN
# =====================================================================
# For a drone that handles its own line plus one tile on each side.
# Lines are 3 apart, rounded up, so every tile is reached. When ws isn't
# a multiple of 3, the last line overlaps tiles already covered.
#
# Each entry has 7 items:
#	(direction, count, left_dir, left_incre, right_dir, right_incre, axis)
# Entries alternate: a line (count = ws - 1), then a step to the next
# line (count = 3). left/right/axis are relative to that entry's direction.
# If action() reads the side tiles, take left/right from the first entry and
# keep them for the whole scan. Switching them per entry can miss a tile.
#	for entry in get_snake_scan(ws, North, East):
#		for _ in range(entry[1]):
#			action()
#			move(entry[0])
#	action()
def get_snake_scan(ws, initilal_direction, next_line_dir):
	key = (ws, initilal_direction, next_line_dir)
	if key in _snake_scans:
		return _snake_scans[key]

	preset = list()
	row_direction = initilal_direction
	col_l, col_incre1, col_r, col_incre2, col_axis = _two_sides[next_line_dir]
	
	edge = ws-1
	bands = (ws + 2) // 3
	for j in range(bands):
		row_l, row_incre1, row_r, row_incre2, row_axis = _two_sides[row_direction]
		preset.append((row_direction, edge, row_l, row_incre1, row_r, row_incre2, row_axis))
		if j < bands - 1:
			preset.append((next_line_dir, 3, col_l, col_incre1, col_r, col_incre2, col_axis))
		row_direction = _opposite[row_direction]
		
	_snake_scans[key] = preset
	return preset
