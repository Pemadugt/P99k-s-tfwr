# =====================================================================
#				 Dependency of the m_cache module
# =====================================================================
# Description:
# 	This module is a storage-helper. The purpose is to get the `_delta_moves` preset for the requester
#   as fast as possible using the embedded presets in this module.
#   
# Features:
#	-> Embedded presets for world sizes 3 - 32, built by one loader function.
#	-> Caching, so a preset is built once however often ws changes or is requested again.
#
# About "presets":
#	-> A preset (world policy) is the pair (delta_moves, distances) for one world size.
#	   delta_moves steers how m_cache moves; distances[d] is the move count for delta d.
#	-> Unpacking tuple is free so Easts and Norths can be merged while deltas decide how many time to loop.
#	-> A run has at most 16 steps, which covers any world size up to 32 since the shortest way round is always <= ws // 2.
#	-> Loop over axis one by one with `for dx, dy in  move(dx)/move(dy)`.
#
# FAQ: (0 fans anyways)
# + When will this Utilities become outdated (for the game)?
#	 ->> When the game has non_square field shapes, direction computing depends alot on the property of a square.
#
# + Are you using AI to build this thing?
#    ->> Yes I used AI to generate the presets and I'm not going to write a program for doing this.
#
# + Found an issue with this Util / Having a suggestion, what can i do?
#	 ->> DM me on discord: pemadugt99k. Be respectful!
#															last updated by pemadugt99k on 25/12/26 (DD/MM/YY)

# How the loader works:
#	-> load_world_policy_preset(ws) returns the cached pair, or builds it once and caches it.
#	-> It halves the size range with if/else (32 is tested first), so there is one function
#	   instead of one per size and only the branch for ws runs.
#	-> Each leaf is a finished literal. A tuple literal costs 1 tick whatever its length.
#	-> Only pass sizes 3 to 32. Other values are NOT checked and return a wrong table
#	   (below 3 gets size 3's, above 32 gets size 31's).
#
# A preset:
#	delta_moves is a tuple indexed by the delta d (0 .. ws - 1). Each entry is a tuple of
#	steps, and each step is a pair of directions:
#	  d <= ws // 2 -> d steps of (East, North)
#	  otherwise    -> ws - d steps of (West, South), the shorter way round
#	distances[d] is the number of moves for delta d: min(d, ws - d).
#	m_cache_presets_compute.py builds the same pair (as lists) with loops, for debugging.
#
# Shared step runs:
#	_neN is N steps of East/North, _swN is N steps of West/South, so _ne3 reads as three
#	(East, North) pairs. A table is a tuple of these names.
#	Sizes up to 17 only need the runs up to 8, so only those are built at import.
#	Sizes 18 - 32 build the longer ones (9 - 16) inside their own branch, as locals.

# World policies caching storage
_MR_tuple = (East, North)
_MS_tuple = (West, South)
_universal_delta_moves_dict = dict()

# Step runs shared by every table (sizes up to 17 use only these).
_ne0 = ()
_ne1 = (_MR_tuple,)
_ne2 = (_MR_tuple, _MR_tuple)
_ne3 = (_MR_tuple, _MR_tuple, _MR_tuple)
_ne4 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
_ne5 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
_ne6 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
_ne7 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
_ne8 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
_sw1 = (_MS_tuple,)
_sw2 = (_MS_tuple, _MS_tuple)
_sw3 = (_MS_tuple, _MS_tuple, _MS_tuple)
_sw4 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
_sw5 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
_sw6 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
_sw7 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
_sw8 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)

def load_world_policy_preset(for_ws=get_world_size()):
	if for_ws in _universal_delta_moves_dict:
		return _universal_delta_moves_dict[for_ws]

	# 32 is tested first: it is the most common size.
	if for_ws == 32:
		_ne9 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
		_ne10 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
		_ne11 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
		_ne12 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
		_ne13 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
		_ne14 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
		_ne15 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
		_ne16 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
		_sw9 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
		_sw10 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
		_sw11 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
		_sw12 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
		_sw13 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
		_sw14 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
		_sw15 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
		world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _ne9, _ne10, _ne11, _ne12, _ne13, _ne14, _ne15, _ne16, _sw15, _sw14, _sw13, _sw12, _sw11, _sw10, _sw9, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1))
	else:
		if for_ws <= 17:
			if for_ws <= 10:
				if for_ws <= 6:
					if for_ws <= 4:
						if for_ws <= 3:
							world_policy = ((_ne0, _ne1, _sw1), (0, 1, 1))
						else:
							world_policy = ((_ne0, _ne1, _ne2, _sw1), (0, 1, 2, 1))
					else:
						if for_ws <= 5:
							world_policy = ((_ne0, _ne1, _ne2, _sw2, _sw1), (0, 1, 2, 2, 1))
						else:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _sw2, _sw1), (0, 1, 2, 3, 2, 1))
				else:
					if for_ws <= 8:
						if for_ws <= 7:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _sw3, _sw2, _sw1), (0, 1, 2, 3, 3, 2, 1))
						else:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 3, 2, 1))
					else:
						if for_ws <= 9:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 4, 3, 2, 1))
						else:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 4, 3, 2, 1))
			else:
				if for_ws <= 14:
					if for_ws <= 12:
						if for_ws <= 11:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 5, 4, 3, 2, 1))
						else:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1))
					else:
						if for_ws <= 13:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 2, 1))
						else:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 3, 2, 1))
				else:
					if for_ws <= 16:
						if for_ws <= 15:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 7, 6, 5, 4, 3, 2, 1))
						else:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 3, 2, 1))
					else:
						world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 7, 6, 5, 4, 3, 2, 1))
		else:
			_ne9 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
			_ne10 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
			_ne11 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
			_ne12 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
			_ne13 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
			_ne14 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
			_ne15 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
			_ne16 = (_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple)
			_sw9 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
			_sw10 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
			_sw11 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
			_sw12 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
			_sw13 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
			_sw14 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
			_sw15 = (_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple)
			if for_ws <= 24:
				if for_ws <= 21:
					if for_ws <= 19:
						if for_ws <= 18:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _ne9, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 8, 7, 6, 5, 4, 3, 2, 1))
						else:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _ne9, _sw9, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 9, 8, 7, 6, 5, 4, 3, 2, 1))
					else:
						if for_ws <= 20:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _ne9, _ne10, _sw9, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1))
						else:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _ne9, _ne10, _sw10, _sw9, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1))
				else:
					if for_ws <= 23:
						if for_ws <= 22:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _ne9, _ne10, _ne11, _sw10, _sw9, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1))
						else:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _ne9, _ne10, _ne11, _sw11, _sw10, _sw9, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1))
					else:
						world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _ne9, _ne10, _ne11, _ne12, _sw11, _sw10, _sw9, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1))
			else:
				if for_ws <= 28:
					if for_ws <= 26:
						if for_ws <= 25:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _ne9, _ne10, _ne11, _ne12, _sw12, _sw11, _sw10, _sw9, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1))
						else:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _ne9, _ne10, _ne11, _ne12, _ne13, _sw12, _sw11, _sw10, _sw9, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1))
					else:
						if for_ws <= 27:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _ne9, _ne10, _ne11, _ne12, _ne13, _sw13, _sw12, _sw11, _sw10, _sw9, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1))
						else:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _ne9, _ne10, _ne11, _ne12, _ne13, _ne14, _sw13, _sw12, _sw11, _sw10, _sw9, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1))
				else:
					if for_ws <= 30:
						if for_ws <= 29:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _ne9, _ne10, _ne11, _ne12, _ne13, _ne14, _sw14, _sw13, _sw12, _sw11, _sw10, _sw9, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1))
						else:
							world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _ne9, _ne10, _ne11, _ne12, _ne13, _ne14, _ne15, _sw14, _sw13, _sw12, _sw11, _sw10, _sw9, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1))
					else:
						world_policy = ((_ne0, _ne1, _ne2, _ne3, _ne4, _ne5, _ne6, _ne7, _ne8, _ne9, _ne10, _ne11, _ne12, _ne13, _ne14, _ne15, _sw15, _sw14, _sw13, _sw12, _sw11, _sw10, _sw9, _sw8, _sw7, _sw6, _sw5, _sw4, _sw3, _sw2, _sw1), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1))

	_universal_delta_moves_dict[for_ws] = world_policy
	return world_policy
