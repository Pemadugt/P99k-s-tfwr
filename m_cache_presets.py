# Direction tuples: the index is the distance, so _east_sunrise[3] is
# (East, East, East). 17 entries (0..16) cover any world up to 32 wide,
# since the shortest way round is never more than half the world.
# Loop over one with `for d in tuple: move(d)`.

_east_sunrise = (
	(),
	(East,),
	(East, East),
	(East, East, East),
	(East, East, East, East),
	(East, East, East, East, East),
	(East, East, East, East, East, East),
	(East, East, East, East, East, East, East),
	(East, East, East, East, East, East, East, East),
	(East, East, East, East, East, East, East, East, East),
	(East, East, East, East, East, East, East, East, East, East),
	(East, East, East, East, East, East, East, East, East, East, East),
	(East, East, East, East, East, East, East, East, East, East, East, East),
	(East, East, East, East, East, East, East, East, East, East, East, East, East),
	(East, East, East, East, East, East, East, East, East, East, East, East, East, East),
	(East, East, East, East, East, East, East, East, East, East, East, East, East, East, East),
	(East, East, East, East, East, East, East, East, East, East, East, East, East, East, East, East),
)

_west_sunset = (
	(),
	(West,),
	(West, West),
	(West, West, West),
	(West, West, West, West),
	(West, West, West, West, West),
	(West, West, West, West, West, West),
	(West, West, West, West, West, West, West),
	(West, West, West, West, West, West, West, West),
	(West, West, West, West, West, West, West, West, West),
	(West, West, West, West, West, West, West, West, West, West),
	(West, West, West, West, West, West, West, West, West, West, West),
	(West, West, West, West, West, West, West, West, West, West, West, West),
	(West, West, West, West, West, West, West, West, West, West, West, West, West),
	(West, West, West, West, West, West, West, West, West, West, West, West, West, West),
	(West, West, West, West, West, West, West, West, West, West, West, West, West, West, West),
	(West, West, West, West, West, West, West, West, West, West, West, West, West, West, West, West),
)

_north_skyward = (
	(),
	(North,),
	(North, North),
	(North, North, North),
	(North, North, North, North),
	(North, North, North, North, North),
	(North, North, North, North, North, North),
	(North, North, North, North, North, North, North),
	(North, North, North, North, North, North, North, North),
	(North, North, North, North, North, North, North, North, North),
	(North, North, North, North, North, North, North, North, North, North),
	(North, North, North, North, North, North, North, North, North, North, North),
	(North, North, North, North, North, North, North, North, North, North, North, North),
	(North, North, North, North, North, North, North, North, North, North, North, North, North),
	(North, North, North, North, North, North, North, North, North, North, North, North, North, North),
	(North, North, North, North, North, North, North, North, North, North, North, North, North, North, North),
	(North, North, North, North, North, North, North, North, North, North, North, North, North, North, North, North),
)

_south_bedrock = (
	(),
	(South,),
	(South, South),
	(South, South, South),
	(South, South, South, South),
	(South, South, South, South, South),
	(South, South, South, South, South, South),
	(South, South, South, South, South, South, South),
	(South, South, South, South, South, South, South, South),
	(South, South, South, South, South, South, South, South, South),
	(South, South, South, South, South, South, South, South, South, South),
	(South, South, South, South, South, South, South, South, South, South, South),
	(South, South, South, South, South, South, South, South, South, South, South, South),
	(South, South, South, South, South, South, South, South, South, South, South, South, South),
	(South, South, South, South, South, South, South, South, South, South, South, South, South, South),
	(South, South, South, South, South, South, South, South, South, South, South, South, South, South, South),
	(South, South, South, South, South, South, South, South, South, South, South, South, South, South, South, South),
)

# Cache per world size: ws -> list of direction tuples.
#
# For advanced use, you can modify these dicts with the pre_computed deltas
# so when m_cache calls, it just return the deltas immidietly without computing.
_universal_delta_move_x = dict()
_universal_delta_move_y = dict()

# Returns (delta_moves_x, delta_moves_y) for a world of width ws.
# Use as: for d in delta_moves_x[to_x - get_pos_x()]:
#             move(d)
#         for d in delta_moves_y[to_y - get_pos_y()]:
#             move(d)
#
# The list is indexed by the delta (target - current):
#   0..half    -> go East / North that many tiles
#   above half -> go West / South the shorter way round
# Negative deltas work through Python's negative indexing: index -k is the
# same slot as ws - k, which is exactly the wrap-around.
def compute_delta_presets(ws, half):
	if not ws in _universal_delta_move_x:
		delta_moves_x = list()
		delta_moves_y = list()

		seam = half + 1
		for d in range(0, seam):
			# d <= half: shorter (or equal) to go East / North
			delta_moves_x.append(_east_sunrise[d])
			delta_moves_y.append(_north_skyward[d])

		for d in range(seam, ws):
			# otherwise go the other way: ws - d tiles West / South
			reverse_d = ws - d
			delta_moves_x.append(_west_sunset[reverse_d])
			delta_moves_y.append(_south_bedrock[reverse_d])
		
		_universal_delta_move_x[ws] = delta_moves_x
		_universal_delta_move_y[ws] = delta_moves_y

		return delta_moves_x, delta_moves_y
	return _universal_delta_move_x[ws], _universal_delta_move_y[ws]
