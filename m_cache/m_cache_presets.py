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
#															last updated by pemadugt99k on 10/12/26 (DD/MM/YY)

# Initialisation set
_compute_dependencies_isloaded = False #debug mode
_preset_loaders_isloaded = False
_MR_tuple = (East, North)
_MS_tuple = (West, South)

def load_computing_compoments():
	global _east_north_sunrise
	global _west_south_sunset
	global _universal_delta_moves_dict
	global _compute_dependencies_isloaded
	
	_universal_delta_moves_dict = dict()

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
# loadN() returns the preset for world size N (the getter indexes with ws).
# It is a tuple indexed by the delta d (0 .. ws - 1). Each entry is a tuple of
# steps, and each step is a pair of directions:
#   d <= ws // 2 -> d steps of (East, North)
#   otherwise    -> ws - d steps of (West, South), the shorter way round
#   These tuples are the actual outputs from the compute_delta_presets() just converted to tuples.
# Every pair is the shared _MR_tuple / _MS_tuple, so nothing is rebuilt per step.
# The loaders are defined (as globals) by load_preset_loaders() the first time a preset is requested.
# Loaders run once per world size (see get_delta_moves_preset below).
# afterwards the tuple is cached in _universal_delta_moves_list and _loaded_presets_state marks it.

def load_preset_loaders():
	global _universal_delta_moves_loaders
	global _loaded_presets_state
	global _universal_delta_moves_list
	global _preset_loaders_isloaded
	global load0
	global load1
	global load2
	global load3
	global load4
	global load5
	global load6
	global load7
	global load8
	global load9
	global load10
	global load11
	global load12
	global load13
	global load14
	global load15
	global load16
	global load17
	global load18
	global load19
	global load20
	global load21
	global load22
	global load23
	global load24
	global load25
	global load26
	global load27
	global load28
	global load29
	global load30
	global load31
	global load32

	def load0():
		return "lol, why you need this util with these world sizes?"

	def load1():
		return "lol, why you need this util with these world sizes?"

	def load2():
		return "lol, why you need this util with these world sizes?"

	def load3():
		return (
			(),
			(_MR_tuple,),
			(_MS_tuple,),
		)

	def load4():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MS_tuple,),
		)

	def load5():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load6():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load7():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load8():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load9():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load10():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load11():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load12():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load13():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load14():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load15():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load16():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load17():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load18():
		return (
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
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load19():
		return (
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
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load20():
		return (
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
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load21():
		return (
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
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load22():
		return (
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
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load23():
		return (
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
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load24():
		return (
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
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load25():
		return (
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
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load26():
		return (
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
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load27():
		return (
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
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load28():
		return (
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
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load29():
		return (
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
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load30():
		return (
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
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load31():
		return (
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
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	def load32():
		return (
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
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		)

	_universal_delta_moves_loaders = (
		load0, load1, load2, load3, load4, load5, load6, load7,
		load8, load9, load10, load11, load12, load13, load14, load15,
		load16, load17, load18, load19, load20, load21, load22, load23,
		load24, load25, load26, load27, load28, load29, load30, load31,
		load32,
	)

	_loaded_presets_state = [
		False, False, False, False, False, False, False, False,
		False, False, False, False, False, False, False, False,
		False, False, False, False, False, False, False, False,
		False, False, False, False, False, False, False, False,
		False,
	]

	_universal_delta_moves_list = [
		None, None, None, None, None, None, None, None,
		None, None, None, None, None, None, None, None,
		None, None, None, None, None, None, None, None,
		None, None, None, None, None, None, None, None,
		None,
	]

	_preset_loaders_isloaded = True

# =====================================================================
#						Presets Catcher
#		  load & return the delta_moves preset dependingly
# =====================================================================
# All the precomputed compoments will be initialised by load_preset_loaders().
# This is the recomended function to call for getting preset, and is the default hard-coded in m_cache request_ws_update().
def get_delta_moves_preset(for_world_size = get_world_size()):
	if not _preset_loaders_isloaded:
		load_preset_loaders()

	ws = for_world_size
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
