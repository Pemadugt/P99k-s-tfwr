# =====================================================================
#							   A non-caching version of m_cache
#          Computes the path directly every move call.
#        Same in usage - implementation, performance differs.
# =====================================================================

# Module local-Cache
_ws 		 = "Uninitialised"
_half 		 = "Uninitialised"

# =====================================================================
#							   MAIN MOVE UTILS
# =====================================================================
# Zero tick function letting this util to inject custom operation between moves
# Note that custom operation increases tick cost and only non-return works.
def enable_no_operation():
	global _operation
	def _operation():
		return
	
enable_no_operation() 
	
# Helper for straight linear moves
def move_to_axis(current, target, positive_dir, negative_dir):
	delta = (target - current) % _ws
	if delta <= _half: # Check if shorter when wraping back
		for _ in range(delta):
			_operation()
			move(positive_dir)
	else:
		for _ in range(_ws, delta, -1):
			_operation()
			move(negative_dir)

# Horizontal moves (6->7 logic ticks)
def move_x(to_B, from_A=get_pos_x()):
	move_to_axis(from_A, to_B, East, West)
	
# Vertical moves (same as horizontal)
def move_y(to_B, from_A=get_pos_y()):
	move_to_axis(from_A, to_B, North, South)

# Move everywhere (12->14 logic ticks)
# 	Total: (12->14) + 200*n
#	n is moves made, each costs 200 ticks.

def move_to(to_x, to_y,
	from_x=get_pos_x(),
	from_y=get_pos_y()):
		
	move_x(to_x, from_x)
	move_y(to_y, from_y)
	
# Moves the drone without toroidal wrapping from its current position to its
# destination postion. Costs 8-10 + n*200 ticks.
def bounded_move_to(to_x, to_y,
	from_x=get_pos_x(),
	from_y=get_pos_y()):
		
	for _ in range(from_x, to_x):
		_operation()
		move(East)
	for _ in range(to_x, from_x):
		_operation()
		move(West)

	for _ in range(from_y, to_y):
		_operation()
		move(North)
	for _ in range(to_y, from_y):
		_operation()
		move(South)

# =====================================================================
#						   DISTANCE COMPUTATION
# =====================================================================
# Get the distance in moves between two tiles.
# 	Input: (x,y) value of the target x_tile.
#   Advanced use: input your custom coordinates (check comments below)

# Get straight linear distance (one axis)
def get_axis_distance(from_A, to_B):
	delta = (from_A - to_B) % _ws
	if delta < _half:
		return delta
	else:
		return _ws - delta

# Advanced calls have all the arguments inputed in which are
# the coordinates of the target tile and the second tile.

# Costs 9-11 ticks depending on *args input and cases.
def get_distance(x_tile2, y_tile2,
	# Default args evaluated when called but unprovided.
	# Assumes from the tile below the drone to any tile:
	x_tile1 = get_pos_x(),
	y_tile1 = get_pos_y()):

	x_dist = get_axis_distance(x_tile1, x_tile2)
	y_dist = get_axis_distance(y_tile1, y_tile2)
	return x_dist + y_dist

# =====================================================================
#								OFFSETTING
# =====================================================================
# Get the coordinate offsetted by an 'x' and 'y' value:
# 	Takes both positive and negative offset intengers as inputs.
#
#	It's like simulating where the drone will end up on
#	if you move by an offset times: 
#		+) '+offset' for 'North', 'East' & '-offset' for 'South', 'West'.

# Single-axis offsetting helpers
# Costs as half the get_coordinate_by_offset()
def get_x_axis_by_offset(offset, from_x = get_pos_x()):
	return (from_x + offset) % _ws
def get_y_axis_by_offset(offset, from_y = get_pos_y()):
	return (from_y + offset) % _ws

# Costs 4-6 ticks depending on *args input
def get_coordinate_by_offset(offset_x, offset_y,
	# Default args evaluated when called but unprovided
	# Assumes offsetting from the tile below the drone
	from_x = get_pos_x(),
	from_y = get_pos_y()):
	offsetted_x = get_x_axis_by_offset(offset_x, from_x)
	offsetted_y = get_y_axis_by_offset(offset_y, from_y)
	return offsetted_x, offsetted_y

# =====================================================================
#					  INITIALISATION & UPDATING SIZE
# =====================================================================
# Useful for running resets & simulations where world size changes
def request_ws_update(new_ws = get_world_size):
	global _ws
	global _half
	_ws = new_ws
	_half = _ws // 2
	return _half
