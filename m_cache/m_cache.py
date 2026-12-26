# =====================================================================
#			Pemadugt99k's Moving utils - Blazingly fast
# =====================================================================
# Description:
# 	This module is a combination of moving utilities you'd probaby used alot.
#   The purpose of this Util is to present moving, distance calculation and offsetting actions in a optimised way.
#   
# Importing:
#   Import by name, then tell the module the world size before the first use:
#       
#       # request_ws_update must be imported
#       from m_cache import request_ws_update, move_to, get_distance
#       request_ws_update() # again after every world size change
#       move_to(5, 7)
#
#   Notes:
#       `from m_cache import *` makes get_time(), get_tick_count() and quick_print()
#       cost 1 tick per call instead of 0. move() and other built-ins are unchanged.
#       Don't import the _variables: you get a copy taken before request_ws_update() ran.
#       Don't import the same name twice, or from both m and m_cache: the later
#       import wins, each call to it then costs 1 extra tick, and it fails unless
#       its own module was set up.
#       m_cache_presets must sit next to this file. m_cache imports it for you.
#
# Features:
#	-> move_to(to_x, to_y)  : Move everywhere on the field on the shortest path by an given target coordinate; calls move_x, move_y.
#   -> move_x(to_x)                 : Move horizontally on the field from the given x; move(East/West).
#   -> move_y(to_y)                 : Move vertically on the field from the given y; move(North/South).
#	-> get_axis_distance(from_a, to_b)                 : Gets an intenger of the distance in moves between two given coordinates (same axis).
#   -> get_distance(x_tile2, y_tile2, x_tile1, y_tile1): Gets the number of moves between two tiles 2D version of get_axis_distance().
#   -> get_x_axis_by_offset(offset, from_x)            : Gets x coordinate after shifting by an offset, wrapped.
#   -> get_y_axis_by_offset(offset, from_y)            : Gets y coordinate after shifting by an offset, wrapped.
#   -> get_coordinate_by_offset(offset_x, offset_y, from_x, from_y): Both coordinates after an offset, as (x, y).
#   -> request_ws_update(new_ws)                                   : Tells the module the world size,
#                                                                    returns (delta_moves, distances) for debugging.
#
#															last updated by pemadugt99k on 25/12/26 (DD/MM/YY)

# Dependency
from m_cache_presets import load_world_policy_preset

# Module local-Cache
_ws           = "Uninitialised"
_dist_map     = "Uninitialised"
_delta_moves  = "Uninitialised"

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
#   from m_cache import request_ws_update, move_to, enable_my_operation, enable_no_operation
#   request_ws_update()
#
#   enable_my_operation()
#   move_to(x, y)              # runs your operation on every step
#   enable_no_operation()      # turn it off so the next move_to() doesn't do it again
#
# An enable_* function written in your own script has no effect: `global _operation`
# there sets your script's variable, not this module's.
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
# Costs 2 ticks: subtraction and index.
def get_axis_distance(from_a, to_b):
	# _dist[delta] is the move count the shorter way round. It is the same
	# for both axes, and negative deltas wrap through negative indexing.
	return _dist_map[to_b - from_a]

# Advanced calls have all the arguments given in which are
# the coordinates of the target tile and the second tile.
#      Call e.g: get_distance(1, 1, 0, 0) -> 2

# Costs 5 ticks with all arguments given: 2 per axis, plus 1 for the final
# addition. Leaving the defaults out adds whatever get_pos_x()/get_pos_y()
# cost when called.
def get_distance(x_tile2, y_tile2,
	# Default args evaluated when called but unprovided.
	# Assumes from the tile below the drone to any tile:
	x_tile1=get_pos_x(),
	y_tile1=get_pos_y()):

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
def get_x_axis_by_offset(offset, from_x=get_pos_x()):
	return (from_x + offset) % _ws
def get_y_axis_by_offset(offset, from_y=get_pos_y()):
	return (from_y + offset) % _ws

# Costs 5 ticks with all arguments given, 7 with both from_x and from_y left out.
def get_coordinate_by_offset(offset_x, offset_y,
	# Default args evaluated when called but unprovided
	# Assumes offsetting from the tile below the drone
	from_x=get_pos_x(),
	from_y=get_pos_y()):
	offsetted_x=get_x_axis_by_offset(offset_x, from_x)
	offsetted_y=get_y_axis_by_offset(offset_y, from_y)
	return offsetted_x, offsetted_y

# =====================================================================
#					  INITIALISATION & SIZE UPDATING
# =====================================================================
# Call this before using the module, and again whenever the world size changes
# (resets & simulations, 3 -> 32). A size that was loaded before comes from the
# cache in m_cache_presets, so calling it again is cheap.
def request_ws_update(new_ws=get_world_size()):
	global _ws
	global _dist_map
	global _delta_moves
	_ws = new_ws
	world_policy = load_world_policy_preset(_ws)
	_delta_moves, _dist_map = world_policy
	return world_policy # free return, for debug purposes
