# =====================================================================
#				 Snake path presets (flat direction tuples)
# =====================================================================
# get_snake_preset(main_dir, next_line_dir, ws) returns one flat tuple of
# ws*ws - 1 directions that snakes over a ws x ws field, starting from
# whichever tile the drone is on (the field wraps around).
#	-> main_dir     : direction along each line.
#	-> next_line_dir: direction to the next line, perpendicular to main_dir.
#	-> ws           : 0 to 32. Sizes 0 and 1 give an empty tuple.
#
# Usage:
#	from m_snake_presets import get_snake_preset
#	for d in get_snake_preset(North, East):
#		action()
#		move(d)
#	action()
#
# Each preset is built once, then cached. Load it before spawning drones.
# In the literals below, one source line is one line of the snake.

_snake_presets = dict()
_snake_loaders_isloaded = False

def load_snake_loaders():
	global _snake_loaders
	global _snake_loaders_isloaded
	global load_snake0
	global load_snake1
	global load_snake2
	global load_snake3
	global load_snake4
	global load_snake5
	global load_snake6
	global load_snake7
	global load_snake8
	global load_snake9
	global load_snake10
	global load_snake11
	global load_snake12
	global load_snake13
	global load_snake14
	global load_snake15
	global load_snake16
	global load_snake17
	global load_snake18
	global load_snake19
	global load_snake20
	global load_snake21
	global load_snake22
	global load_snake23
	global load_snake24
	global load_snake25
	global load_snake26
	global load_snake27
	global load_snake28
	global load_snake29
	global load_snake30
	global load_snake31
	global load_snake32

	def load_snake0(main_dir, next_line_dir):
		return ()

	def load_snake1(main_dir, next_line_dir):
		return ()

	def load_snake2(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, East,
					South
				)
			if next_line_dir == West:
				return (
					North, West,
					South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, East,
					North
				)
			if next_line_dir == West:
				return (
					South, West,
					North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, North,
					West
				)
			if next_line_dir == South:
				return (
					East, South,
					West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, North,
					East
				)
			if next_line_dir == South:
				return (
					West, South,
					East
				)

	def load_snake3(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, East,
					South, South, East,
					North, North
				)
			if next_line_dir == West:
				return (
					North, North, West,
					South, South, West,
					North, North
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, East,
					North, North, East,
					South, South
				)
			if next_line_dir == West:
				return (
					South, South, West,
					North, North, West,
					South, South
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, North,
					West, West, North,
					East, East
				)
			if next_line_dir == South:
				return (
					East, East, South,
					West, West, South,
					East, East
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, North,
					East, East, North,
					West, West
				)
			if next_line_dir == South:
				return (
					West, West, South,
					East, East, South,
					West, West
				)

	def load_snake4(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, East,
					South, South, South, East,
					North, North, North, East,
					South, South, South
				)
			if next_line_dir == West:
				return (
					North, North, North, West,
					South, South, South, West,
					North, North, North, West,
					South, South, South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, East,
					North, North, North, East,
					South, South, South, East,
					North, North, North
				)
			if next_line_dir == West:
				return (
					South, South, South, West,
					North, North, North, West,
					South, South, South, West,
					North, North, North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, North,
					West, West, West, North,
					East, East, East, North,
					West, West, West
				)
			if next_line_dir == South:
				return (
					East, East, East, South,
					West, West, West, South,
					East, East, East, South,
					West, West, West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, North,
					East, East, East, North,
					West, West, West, North,
					East, East, East
				)
			if next_line_dir == South:
				return (
					West, West, West, South,
					East, East, East, South,
					West, West, West, South,
					East, East, East
				)

	def load_snake5(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, East,
					South, South, South, South, East,
					North, North, North, North, East,
					South, South, South, South, East,
					North, North, North, North
				)
			if next_line_dir == West:
				return (
					North, North, North, North, West,
					South, South, South, South, West,
					North, North, North, North, West,
					South, South, South, South, West,
					North, North, North, North
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, East,
					North, North, North, North, East,
					South, South, South, South, East,
					North, North, North, North, East,
					South, South, South, South
				)
			if next_line_dir == West:
				return (
					South, South, South, South, West,
					North, North, North, North, West,
					South, South, South, South, West,
					North, North, North, North, West,
					South, South, South, South
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, North,
					West, West, West, West, North,
					East, East, East, East, North,
					West, West, West, West, North,
					East, East, East, East
				)
			if next_line_dir == South:
				return (
					East, East, East, East, South,
					West, West, West, West, South,
					East, East, East, East, South,
					West, West, West, West, South,
					East, East, East, East
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, North,
					East, East, East, East, North,
					West, West, West, West, North,
					East, East, East, East, North,
					West, West, West, West
				)
			if next_line_dir == South:
				return (
					West, West, West, West, South,
					East, East, East, East, South,
					West, West, West, West, South,
					East, East, East, East, South,
					West, West, West, West
				)

	def load_snake6(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, East,
					South, South, South, South, South, East,
					North, North, North, North, North, East,
					South, South, South, South, South, East,
					North, North, North, North, North, East,
					South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, West,
					South, South, South, South, South, West,
					North, North, North, North, North, West,
					South, South, South, South, South, West,
					North, North, North, North, North, West,
					South, South, South, South, South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, East,
					North, North, North, North, North, East,
					South, South, South, South, South, East,
					North, North, North, North, North, East,
					South, South, South, South, South, East,
					North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, West,
					North, North, North, North, North, West,
					South, South, South, South, South, West,
					North, North, North, North, North, West,
					South, South, South, South, South, West,
					North, North, North, North, North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, North,
					West, West, West, West, West, North,
					East, East, East, East, East, North,
					West, West, West, West, West, North,
					East, East, East, East, East, North,
					West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, South,
					West, West, West, West, West, South,
					East, East, East, East, East, South,
					West, West, West, West, West, South,
					East, East, East, East, East, South,
					West, West, West, West, West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, North,
					East, East, East, East, East, North,
					West, West, West, West, West, North,
					East, East, East, East, East, North,
					West, West, West, West, West, North,
					East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, South,
					East, East, East, East, East, South,
					West, West, West, West, West, South,
					East, East, East, East, East, South,
					West, West, West, West, West, South,
					East, East, East, East, East
				)

	def load_snake7(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, East,
					South, South, South, South, South, South, East,
					North, North, North, North, North, North, East,
					South, South, South, South, South, South, East,
					North, North, North, North, North, North, East,
					South, South, South, South, South, South, East,
					North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, West,
					South, South, South, South, South, South, West,
					North, North, North, North, North, North, West,
					South, South, South, South, South, South, West,
					North, North, North, North, North, North, West,
					South, South, South, South, South, South, West,
					North, North, North, North, North, North
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, East,
					North, North, North, North, North, North, East,
					South, South, South, South, South, South, East,
					North, North, North, North, North, North, East,
					South, South, South, South, South, South, East,
					North, North, North, North, North, North, East,
					South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, West,
					North, North, North, North, North, North, West,
					South, South, South, South, South, South, West,
					North, North, North, North, North, North, West,
					South, South, South, South, South, South, West,
					North, North, North, North, North, North, West,
					South, South, South, South, South, South
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, North,
					West, West, West, West, West, West, North,
					East, East, East, East, East, East, North,
					West, West, West, West, West, West, North,
					East, East, East, East, East, East, North,
					West, West, West, West, West, West, North,
					East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, South,
					West, West, West, West, West, West, South,
					East, East, East, East, East, East, South,
					West, West, West, West, West, West, South,
					East, East, East, East, East, East, South,
					West, West, West, West, West, West, South,
					East, East, East, East, East, East
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, North,
					East, East, East, East, East, East, North,
					West, West, West, West, West, West, North,
					East, East, East, East, East, East, North,
					West, West, West, West, West, West, North,
					East, East, East, East, East, East, North,
					West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, South,
					East, East, East, East, East, East, South,
					West, West, West, West, West, West, South,
					East, East, East, East, East, East, South,
					West, West, West, West, West, West, South,
					East, East, East, East, East, East, South,
					West, West, West, West, West, West
				)

	def load_snake8(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East
				)

	def load_snake9(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West
				)

	def load_snake10(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East
				)

	def load_snake11(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West
				)

	def load_snake12(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East
				)

	def load_snake13(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West
				)

	def load_snake14(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East
				)

	def load_snake15(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)

	def load_snake16(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)

	def load_snake17(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)

	def load_snake18(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)

	def load_snake19(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)

	def load_snake20(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)

	def load_snake21(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)

	def load_snake22(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)

	def load_snake23(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)

	def load_snake24(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)

	def load_snake25(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)

	def load_snake26(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)

	def load_snake27(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)

	def load_snake28(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)

	def load_snake29(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)

	def load_snake30(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)

	def load_snake31(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)

	def load_snake32(main_dir, next_line_dir):
		if main_dir == North:
			if next_line_dir == East:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
			if next_line_dir == West:
				return (
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South
				)
		if main_dir == South:
			if next_line_dir == East:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, East,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, East,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
			if next_line_dir == West:
				return (
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, West,
					South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, West,
					North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North
				)
		if main_dir == East:
			if next_line_dir == North:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
			if next_line_dir == South:
				return (
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West
				)
		if main_dir == West:
			if next_line_dir == North:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, North,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, North,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)
			if next_line_dir == South:
				return (
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, South,
					West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, South,
					East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East
				)

	_snake_loaders = (
		load_snake0,  load_snake1,  load_snake2,  load_snake3,  load_snake4,  load_snake5,  load_snake6,  load_snake7,  load_snake8,  load_snake9,
		load_snake10, load_snake11, load_snake12, load_snake13, load_snake14, load_snake15, load_snake16, load_snake17, load_snake18, load_snake19,
		load_snake20, load_snake21, load_snake22, load_snake23, load_snake24, load_snake25, load_snake26, load_snake27, load_snake28, load_snake29,
		load_snake30, load_snake31, load_snake32
	)
	_snake_loaders_isloaded = True

def get_snake_preset(main_dir, next_line_dir, for_world_size=get_world_size()):
	if not _snake_loaders_isloaded:
		load_snake_loaders()

	key = (main_dir, next_line_dir, for_world_size)
	if not key in _snake_presets:
		loader_func = _snake_loaders[for_world_size]
		_snake_presets[key] = loader_func(main_dir, next_line_dir)
	return _snake_presets[key]
