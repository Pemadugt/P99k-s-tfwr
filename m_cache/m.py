# =====================================================================
#			Pemadugt99k's Moving utils (arithmetic version)
# =====================================================================
# Description:
# 	This module is a combination of moving utilities you'd probaby used alot.
#   The purpose of this Util is to present moving, distance calculation and offsetting actions in a optimised way.
#   This version computes every path when called. m_cache does the same job with precomputed table lookups;
#   it is faster, but needs m_cache_presets and has no bounded moves.
#   
# Importing:
#   Import by feature names, then tell the module the world size before the first use:
#
#       # request_ws_update must be imported.
#       from m import request_ws_update, move_to, get_distance 
#       request_ws_update() # again after every world size change
#       move_to(5, 7)
#   
#   Notes:
#       `from m import *` makes get_time(), get_tick_count() and quick_print()
#       cost 1 tick per call instead of 0. move() and other built-ins are unchanged.
#       Don't import the _variables: you get a copy taken before request_ws_update() ran.
#       Don't import the same name twice, or from both m and m_cache: the later
#       import wins, each call to it then costs 1 extra tick, and it fails unless
#       its own module was set up.
#
#   World size:
#       The bounded_* moves never read the world size. They work on every farm,
#       without request_ws_update(). Everything else needs it.
#
# Features:
#	-> move_to(to_x, to_y)  : Move everywhere on the field on the shortest path by an given target coordinate; calls move_x, move_y.
#   -> move_x(to_x)                 : Move horizontally on the field from the given x; move(East/West).
#   -> move_y(to_y)                 : Move vertically on the field from the given y; move(North/South).
#   -> bounded_move_to(to_x, to_y)  : Move everywhere on the field, logically faster than move_to but doesn't wrap around the map.
#   -> bounded_move_x(to_x)         : Bounded horizontal move, bounded_move_to calls these helpers.
#   -> bounded_move_y(to_y)         : Bounded vertical move.
#	-> get_axis_distance(from_a, to_b)                 : Gets an intenger of the distance in moves between two given coordinates (same axis).
#   -> get_distance(x_tile2, y_tile2, x_tile1, y_tile1): Gets the number of moves between two tiles 2D version of get_axis_distance().
#   -> get_x_axis_by_offset(offset, from_x)            : Gets x coordinate after shifting by an offset, wrapped.
#   -> get_y_axis_by_offset(offset, from_y)            : Gets y coordinate after shifting by an offset, wrapped.
#   -> get_coordinate_by_offset(offset_x, offset_y, from_x, from_y): Both coordinates after an offset, as (x, y).
#   -> request_ws_update(new_ws)                                   : Tells the module the world size, returns ws // 2.
#
#															last updated by pemadugt99k on 25/12/26 (DD/MM/YY)

# Module local-Cache
_ws 		 = "Uninitialised"
_half 		 = "Uninitialised"

# =====================================================================
#							 Main Move Utils
# =====================================================================
# CUSTOM OPERATIONS!:
# Every step moves and then runs _operation(), so every tile you arrive on
# is operated on, including the target, but not the tile you start on.
# Switching the operation costs 1 tick (defining a function).
# To write your own operation, add an enable_* function to THIS file (template below),
# then import it by name together with enable_no_operation:
#
#   from m import request_ws_update, move_to, enable_my_operation, enable_no_operation
#   request_ws_update()
#
#   enable_my_operation()
#   move_to(x, y)              # runs your operation on every step
#   enable_no_operation()      # turn it off so the next move_to() doesn't do it again
#
# An enable_* function written in your own script has no effect: `global _operation`
# there sets your script's variable, not this module's.
#
# Reading and assigning globals is free, so an operation (custom operate def) can be steered by;
# setting a global before the moves.

# Default operation: does nothing.
def enable_no_operation():
	global _operation
	def _operation():
		return
	
enable_no_operation() 

# Template for a custom operation:
# def enable_my_operation():
# 	global _operation
# 	def _operation():
# 		... your code ...

# Helper for straight linear moves
def move_to_axis(current, target, positive_dir, negative_dir):
	delta = (target - current) % _ws # 2 ticks
	if delta <= _half: # Check if shorter when wraping back, 2 ticks
		for _ in range(delta): # 2 ticks
			move(positive_dir)
			_operation()
	else:
		for _ in range(_ws, delta, -1):
			move(negative_dir)
			_operation()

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
# destination postion. Costs 8-10 + n*200 ticks, 4 ticks per axis (two range loops).
def bounded_move_x(to_x, from_x=get_pos_x()):
	for _ in range(from_x, to_x):
		move(East)
		_operation()
	for _ in range(to_x, from_x):
		move(West)
		_operation()

def bounded_move_y(to_y, from_y=get_pos_y()):
	for _ in range(from_y, to_y):
		move(North)
		_operation()
	for _ in range(to_y, from_y):
		move(South)
		_operation()

def bounded_move_to(to_x, to_y,
	from_x=get_pos_x(),
	from_y=get_pos_y()):

	bounded_move_x(to_x, from_x)
	bounded_move_y(to_y, from_y)

# =====================================================================
#						   DISTANCE COMPUTATION
# =====================================================================
# Get the distance in moves between two tiles.
# 	Input: (x,y) value of the target x_tile.
#   Advanced use: input your custom coordinates (check comments below)

# Get straight linear distance (one axis)
# Takes the shorter way round. `<=` matters on odd sizes: a delta of exactly
# _half is already the short way (size 5: from 2 to 0 is 2 moves, not 3).
def get_axis_distance(from_A, to_B):
	delta = (from_A - to_B) % _ws
	if delta <= _half:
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
#						      OFFSETTING
# =====================================================================
# Get the coordinate offsetted by an 'x' and 'y' value:
# 	Takes both positive and negative offset intengers as inputs.
#
#	It's like simulating where the drone will end up on
#	if you move by an offset times: 
#		+) '+offset' for 'North', 'East' & '-offset' for 'South', 'West'.

# Single-axis offsetting helpers
# Costs as half the get_coordinate_by_offset()
def get_x_axis_by_offset(offset, from_x=get_pos_x()):
	return (from_x + offset) % _ws
def get_y_axis_by_offset(offset, from_y=get_pos_y()):
	return (from_y + offset) % _ws

# Costs 4-6 ticks depending on *args input
def get_coordinate_by_offset(offset_x, offset_y,
	# Default args evaluated when called but unprovided
	# Assumes offsetting from the tile below the drone
	from_x=get_pos_x(),
	from_y=get_pos_y()):
	offsetted_x = get_x_axis_by_offset(offset_x, from_x)
	offsetted_y = get_y_axis_by_offset(offset_y, from_y)
	return offsetted_x, offsetted_y

# =====================================================================
#					  INITIALISATION & SIZE UPDATING
# =====================================================================
# Call this before using the module, and again whenever the world size changes
# (resets & simulations). Returns ws // 2.
def request_ws_update(new_ws=get_world_size()):
	global _ws
	global _half
	_ws = new_ws
	_half = _ws // 2
	return _half
