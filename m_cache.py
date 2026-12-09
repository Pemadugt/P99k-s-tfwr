# =====================================================================
#				  Pemadugt99k's Moving utils
# =====================================================================
# Description:
# 	This module is a combination of moving utilities you'd probaby used alot.
#   The purpose of this Util is to present moving, distance calculation and offsetting actions in a optimised way.
#   
# Features:
#	-> move_to(target_x, target_y)  : Move everywhere on the field with by an given target coordinate.
#   -> move_x(to_x)                 : Move horizontally on the field from the current/given x.
#   -> move_y(to_y)                 : Same as move_x but moves vertically.
#	-> get_axis_distance(from_a, to_b)                 : Gets an intenger of the distance in moves between two given coordinates.
#   -> get_distance(x_tile2, y_tile2, x_tile1, y_tile1): A 2D version of get_axis_distance.
#   -> get_x_axis_by_offset(offset, from_x)            : Easy to understand, no explaination needed.
#   -> get_y_axis_by_offset(offset, from_y)            : 
#   -> get_coordinate_by_offset(offset_x, offset_y, from_x, from_y): Offsetting to get the offsetted coords but 2D version.
#
#															last updated by pemadugt99k on 9/12/26 (DD/MM/YY)

# Dependency
from m_cache_presets import compute_delta_presets

# Module local-Cache
_ws 		  = "Uninitialised"
_half         = "Uninitialised"
_delta_moves  = "Uninitialised"

# =====================================================================
#							 Main Move Utils
# =====================================================================
# CUSTOM OPERATIONS!:
# Every step moves and then runs _operation(), so every tile you arrive on
# is operated on, including the target, but not the tile you start on.
# _operation is a global *static* function: calling it costs 0 ticks.
# It must be created with `def` inside an enable_* function. Assigning a
# function to a variable would make each call dynamic (1 tick per step).
# Switching the operation costs 1 tick (the def). Write your own operations
# in this module as enable_* functions (template below) and use them like:
#   
#   from m_cache import *
#   ws = get_world_size()
#   half = request_ws_update(ws)
#
#	enable_my_operation()
#	move_to(x, y, from_x, from_y)   # runs your custom operation on every step.
#	enable_no_operation()           # turn it off so next move_to() won't do the same thing
#
# Reading and assigning globals is free, so an operation (custom operate def) can be steered by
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

# =====================================================================
# Each axis costs about 3 ticks (subtraction, list index, the for loop)
# the loop iterations and move() calls are free apart from the 200 ticks
# each move takes.

# Horizontal moves
def move_x(to_x, from_x=get_pos_x()):
	for dx,_ in _delta_moves[to_x - from_x]:
		move(dx)
		_operation()

# Vertical moves (same as horizontal)
def move_y(to_y, from_y=get_pos_y()):
	for _,dy in _delta_moves[to_y - from_y]:
		move(dy)
		_operation()

# Move everywhere:
#   Logically costs 6 ticks with all arguments given: 3 per axis.
#   Leaving the defaults out adds whatever get_pos_x()/get_pos_y()
#   tick cost when called.
#   
#   Total cost: 6->8 + 200n ticks with n is the moves made.
def move_to(to_x, to_y,
	from_x=get_pos_x(),
	from_y=get_pos_y()):
		
	move_x(to_x, from_x)
	move_y(to_y, from_y)

# =====================================================================
#						   DISTANCE COMPUTATION
# =====================================================================
# Get the distance in moves between two tiles.
# 	Input: (x,y) value of the target x_tile.
#   Advanced use: input your custom coordinates (check comments below)

# Get straight linear distance (one axis)
# Costs 3 ticks: subtraction, list index and len() (1 tick each).
def get_axis_distance(from_a, to_b):
	# The direction tuples already hold exactly the moves needed for a delta,
	# so their len() is the distance, taking the shorter way round. The x and
	# y tuples have equal lengths for the same delta, so either serves.
	return len(_delta_moves[to_b - from_a])

# Advanced calls have all the arguments given in which are
# the coordinates of the target tile and the second tile.
#      Call e.g: get_distance(1, 1, 0, 0) -> 2

# Costs 7 ticks with all arguments given: 3 per axis, plus 1 for the final
# addition. Leaving the defaults out adds whatever get_pos_x()/get_pos_y()
# cost when called.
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
# Get the coordinate offsetted by an given 'x' and 'y' value:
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
#					  INSTALLATON & UPDATING SIZE
# =====================================================================
# Useful for running resets & simulations where world size changes
def request_ws_update(new_ws = get_world_size()):
	global _ws
	global _half
	global _delta_moves
	_ws = new_ws
	_half = _ws // 2
	_delta_moves = compute_delta_presets(_ws, _half)
	return _half # Free return
