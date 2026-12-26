# =====================================================================
#			  Preset computing (debug companion of m_cache_presets)
# =====================================================================
# Builds the same world policies with loops instead of reading the embedded ones.
# This is also how the embedded presets were generated. m_cache never imports this
# file, so it costs nothing unless you import it yourself.
# Needs m_cache_presets. In the game the two files sit side by side; in the
# repository this one is in tools/ and m_cache_presets is one folder up.
#
#	from m_cache_presets_compute import compute_world_policy_presets
#	delta_moves, distances = compute_world_policy_presets(get_world_size())
#
#															last updated by pemadugt99k on 25/12/26 (DD/MM/YY)

from m_cache_presets import _MR_tuple
from m_cache_presets import _MS_tuple
from m_cache_presets import _universal_delta_moves_dict

def _load_computing_components():
	global _east_north_sunrise
	global _west_south_sunset

	# These tables later can be accessed and reuse quickly by indexing.
	# The index vlue is the exact times that _MR_tuple/_MS_tuple duplicates in the indicies.
	# It replaces the for loop to build those indicies by range(d), appending per iteration;
	# So these components is to support computing speed, nothing else is special.

	_east_north_sunrise = (
		(),
		(_MR_tuple,),
		(_MR_tuple, _MR_tuple),
		(_MR_tuple, _MR_tuple, _MR_tuple),
		(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
		(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
		(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
		(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
		(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
		(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
		(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
		(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
		(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
		(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
		(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
		(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
		(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
	)

	_west_south_sunset = (
		(),
		(_MS_tuple,),
		(_MS_tuple, _MS_tuple),
		(_MS_tuple, _MS_tuple, _MS_tuple),
		(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
		(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
		(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
		(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
		(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
		(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
		(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
		(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
		(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
		(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
		(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
		(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
		(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
	)

# =====================================================================
#						  Preset Computing
#		    debug -> also how the world policies were generated
# =====================================================================
# Returns (delta_moves, distances) for a world of width ws, both as lists.
# Not used by m_cache. It shares the cache dict with load_world_policy_preset(), so
# whichever runs first for a size decides what both return for it.
# Cached per world size: key = ws -> (delta_moves, distances).
# 	Access: _universal_delta_moves_dict[ws][0] -> nested direction tuples.
#
# 	Fetching the nest as: 
# 		for dx,_ in _delta_moves[to_x - get_pos_x()]:
#       	move(dx)
#       for _,dy in _delta_moves[to_y - get_pos_y()]:
#           move(dy)
#
# The list is indexed by the delta (target - current):
#   0..half    -> go East / North that many tiles
#   above half -> go West / South the shorter way round
# Negative deltas work through Python's negative indexing: index -k is the
# same slot as ws - k, which is exactly the wrap-around.

def _flag_computing_components_isloaded():
	global _load_computing_components_action
	def _load_computing_components_action():
		return
def _load_computing_components_action():
	_load_computing_components()
	_flag_computing_components_isloaded()

def compute_world_policy_presets(for_ws):
	_load_computing_components_action()

	if for_ws not in _universal_delta_moves_dict:
		delta_moves = list()
		distance_mapping = list()
		half = for_ws // 2
		seam = half + 1

		for d in range(0, seam):
			# d <= half: shorter (or equal) to go East / North
			delta_moves.append(_east_north_sunrise[d])
			distance_mapping.append(d)
		for d in range(for_ws - seam, 0, -1):
			# otherwise go the other way: ws - d tiles West / South
			delta_moves.append(_west_south_sunset[d])
			distance_mapping.append(d)

		world_policy = delta_moves, distance_mapping
		_universal_delta_moves_dict[for_ws] = world_policy

		return world_policy
	return _universal_delta_moves_dict[for_ws]
