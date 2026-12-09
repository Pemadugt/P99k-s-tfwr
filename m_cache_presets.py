# =====================================================================
#				 Dependency of the m_cache module
# =====================================================================
# Description:
# 	This module is a storage-helper. The purpose is to get the `_delta_moves` preset for the requester
#   as fast as possible either via fresh computing or using embedded presets in this module.
#   
# Features:
#	-> Embedded presets, computing compoments which helps to compute faster.
#	-> Simple preset loading system with caching to avoid re-initialising any preset when ws changes or requested again
#
# About "presets":
#	-> Presets are the list/tuple of the computed delta_moves used to steer how m_cache see the world.
#	-> Direction nested tuples: the index is the distance, so _east_north_sunrise[3] is East East East when unpacked.
#	-> Unpacking tuple is free so Easts and Norths can be merged while deltas decide how many time to loop.
#	-> There are 17 entries in total (0->16) covering any world size up to 32 since the shortest way round is always <= ws // 2.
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
#															last updated by pemadugt99k on 9/12/26 (DD/MM/YY)

_compute_dependencies_isloaded = False #debug mode

def load_computing_compoments():
	global _MR_tuple
	global _MS_tuple
	global _east_north_sunrise
	global _west_south_sunset
	global _universal_delta_moves_dict
	global _compute_dependencies_isloaded
	
	_universal_delta_moves_dict = dict()
	
	_MR_tuple = (East, North)
	_MS_tuple = (West, South)

	_MR_tuple = (East, North)
	_MS_tuple = (West, South)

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

	_compute_dependencies_isloaded = True

# Diagonal delta presets, one loader per world size.
#
# loadN() returns a tuple indexed by the delta d (0 .. N-1). Each entry is a
# tuple of steps, and each step is a pair of directions:
#   d <= N // 2 -> d steps of (East, North)
#   otherwise   -> N - d steps of (West, South), the shorter way round
#   These tuples are the actual outputs from the compute_delta_presets() just converted to tuples.
# Loaders run once per world size (see get_delta_moves_preset below).
# afterwards the loader is replaced by the tuple it returned or is it?

def load0():
	return "lol, why you need this util with these world sizes?"

def load1():
	return "lol, why you need this util with these world sizes?"

def load2():
	return "lol, why you need this util with these world sizes?"

def load3():
	return (
		(),
		((East, North),),
		((West, South),),
	)

def load4():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((West, South),),
	)

def load5():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((West, South), (West, South)),
		((West, South),),
	)

def load6():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((West, South), (West, South)),
		((West, South),),
	)

def load7():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load8():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load9():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load10():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load11():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load12():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load13():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load14():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load15():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load16():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load17():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load18():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load19():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load20():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load21():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load22():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load23():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load24():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load25():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load26():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load27():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load28():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load29():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load30():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

def load31():
	return (
		(),
		((East, North),),
		((East, North), (East, North)),
		((East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North), (East, North)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South), (West, South)),
		((West, South), (West, South), (West, South)),
		((West, South), (West, South)),
		((West, South),),
	)

# =====================================================================
#						Presets Catcher
#		  load & return the delta_moves preset dependingly
# =====================================================================
_loaded_presets_state = [
	False, False, False, False, False, False, False, False,
	False, False, False, False, False, False, False, False,
	False, False, False, False, False, False, False, False,
	False, False, False, False, False, False, False, False,
]

_universal_delta_moves_loaders = (
	load0, load1, load2, load3, load4, load5, load6, load7,
	load8, load9, load10, load11, load12, load13, load14, load15,
	load16, load17, load18, load19, load20, load21, load22, load23,
	load24, load25, load26, load27, load28, load29, load30, load31,
)

_universal_delta_moves_list = [
	None, None, None, None, None, None, None, None,
	None, None, None, None, None, None, None, None,
	None, None, None, None, None, None, None, None,
	None, None, None, None, None, None, None, None,
]

def get_delta_moves_preset(for_world_size = get_world_size()):
	ws = for_world_size - 1
	if not _loaded_presets_state[ws]:
		loader_func = _universal_delta_moves_loaders[ws]
		_universal_delta_moves_list[ws] = loader_func()
		_loaded_presets_state[ws] = True
	return _universal_delta_moves_list[ws]

# =====================================================================
#						  Preset Computing
#			debug -> also how the presets were generated
# =====================================================================
# Returns delta_moves for a world of width ws.
# Cached per computed world size: key = ws -> list of nested direction tuples.
# 	Access: _universal_delta_moves_dict[ws] -> list of nested directional tuples.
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
def compute_delta_presets(ws, half):
	if not _compute_dependencies_isloaded:
		load_computing_compoments()

	if not ws in _universal_delta_moves_dict:
		delta_moves = list()

		seam = half + 1
		for d in range(0, seam):
			# d <= half: shorter (or equal) to go East / North
			delta_moves.append(_east_north_sunrise[d])
		for d in range(ws - seam, 0, -1):
			# otherwise go the other way: ws - d tiles West / South
			delta_moves.append(_west_south_sunset[d])
		
		_universal_delta_moves_dict[ws] = delta_moves

		return delta_moves
	return _universal_delta_moves_dict[ws]
