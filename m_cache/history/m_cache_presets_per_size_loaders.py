# =====================================================================
#	OUTDATED - kept for reference only. Nothing imports this file.
# =====================================================================
# The m_cache_presets module as of commit 462b92d: one _load_worldN() loader
# per world size. Replaced on 25/12/26 by ../m_cache_presets.py (one loader,
# shared step runs). Its compute code now lives in
# ../tools/m_cache_presets_compute.py.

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
#	-> A preset (world policy) is the pair (delta_moves, distances) for one world size.
#	   delta_moves steers how m_cache moves; distances[d] is the move count for delta d.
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
#															last updated by pemadugt99k on 25/12/26 (DD/MM/YY)

# World policies caching storage
_MR_tuple = (East, North)
_MS_tuple = (West, South)
_universal_delta_moves_dict = dict()

def _load_computing_components():
	global _east_north_sunrise
	global _west_south_sunset
	global _universal_delta_moves_dict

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


# Diagonal delta presets, one loader per world size.

# _load_worldN() returns (delta_moves, distances) for world size N (the getter indexes with ws).
# distances[d] is the number of moves for delta d: min(d, ws - d).
# delta_moves is a tuple indexed by the delta d (0 .. ws - 1). Each entry is a tuple of
# steps, and each step is a pair of directions:
#   d <= ws // 2 -> d steps of (East, North)
#   otherwise    -> ws - d steps of (West, South), the shorter way round
#   compute_world_policy_presets() builds the same tables, as lists instead of tuples.
# _load_world0, _load_world1 and _load_world2 only return a message: those world sizes aren't supported.
#
# Every pair is the shared _MR_tuple / _MS_tuple, so nothing is rebuilt per step.
# The loaders are defined (as globals) by _load_preset_loaders() the first time a preset is requested.
# A loader runs once per world size (see load_world_policy_preset below);
# afterwards the pair is returned from the _universal_delta_moves_dict cache.

def _load_preset_loaders():
	global _universal_world_policy_loaders
	global _load_world0
	global _load_world1
	global _load_world2
	global _load_world3
	global _load_world4
	global _load_world5
	global _load_world6
	global _load_world7
	global _load_world8
	global _load_world9
	global _load_world10
	global _load_world11
	global _load_world12
	global _load_world13
	global _load_world14
	global _load_world15
	global _load_world16
	global _load_world17
	global _load_world18
	global _load_world19
	global _load_world20
	global _load_world21
	global _load_world22
	global _load_world23
	global _load_world24
	global _load_world25
	global _load_world26
	global _load_world27
	global _load_world28
	global _load_world29
	global _load_world30
	global _load_world31
	global _load_world32

	msg = "lol, why you need this util with these world sizes?"

	def _load_world0():
		return msg

	def _load_world1():
		return msg

	def _load_world2():
		return msg

	def _load_world3():
		return (
			(),
			(_MR_tuple,),
			(_MS_tuple,),
		), (0, 1, 1)

	def _load_world4():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MS_tuple,),
		), (0, 1, 2, 1)

	def _load_world5():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		), (0, 1, 2, 2, 1)

	def _load_world6():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		), (0, 1, 2, 3, 2, 1)

	def _load_world7():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		), (0, 1, 2, 3, 3, 2, 1)

	def _load_world8():
		return (
			(),
			(_MR_tuple,),
			(_MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple),
			(_MR_tuple, _MR_tuple, _MR_tuple, _MR_tuple),
			(_MS_tuple, _MS_tuple, _MS_tuple),
			(_MS_tuple, _MS_tuple),
			(_MS_tuple,),
		), (0, 1, 2, 3, 4, 3, 2, 1)

	def _load_world9():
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
		), (0, 1, 2, 3, 4, 4, 3, 2, 1)

	def _load_world10():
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
		), (0, 1, 2, 3, 4, 5, 4, 3, 2, 1)

	def _load_world11():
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
		), (0, 1, 2, 3, 4, 5, 5, 4, 3, 2, 1)

	def _load_world12():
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
		), (0, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1)

	def _load_world13():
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
		), (0, 1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 2, 1)

	def _load_world14():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 3, 2, 1)

	def _load_world15():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 7, 6, 5, 4, 3, 2, 1)

	def _load_world16():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 3, 2, 1)

	def _load_world17():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 7, 6, 5, 4, 3, 2, 1)

	def _load_world18():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 8, 7, 6, 5, 4, 3, 2, 1)

	def _load_world19():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 9, 8, 7, 6, 5, 4, 3, 2, 1)

	def _load_world20():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1)

	def _load_world21():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1)

	def _load_world22():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1)

	def _load_world23():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1)

	def _load_world24():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1)

	def _load_world25():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1)

	def _load_world26():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1)

	def _load_world27():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1)

	def _load_world28():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1)

	def _load_world29():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1)

	def _load_world30():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1)

	def _load_world31():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1)
	
	def _load_world32():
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
		), (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1)
		
	_universal_world_policy_loaders = (
		_load_world0, _load_world1, _load_world2, _load_world3, _load_world4, _load_world5, _load_world6, _load_world7,
		_load_world8, _load_world9, _load_world10, _load_world11, _load_world12, _load_world13, _load_world14, _load_world15,
		_load_world16, _load_world17, _load_world18, _load_world19, _load_world20, _load_world21, _load_world22, _load_world23,
		_load_world24, _load_world25, _load_world26, _load_world27, _load_world28, _load_world29, _load_world30, _load_world31,
		_load_world32,
	)

# =====================================================================
#						  Presets Catcher
#		    load & return the delta_moves preset dependingly
# =====================================================================
# The loader functions are defined by _load_preset_loaders() on the first request.
# Costs at size 32 (simulator): the first request is about 75 ticks including that
# setup, a new size afterwards about 40, a cached size 3 or less.
# This is the recomended function to call for getting presets, and is the default hard-coded in m_cache request_ws_update().

# One-time setup without an `if` check: _preset_loading_action() starts as the
# real setup, then replaces itself with a no-op (the def costs 1 tick, once),
# so every later call costs 0 ticks.
def _flag_preset_loaders_isloaded():
	global _preset_loading_action
	def _preset_loading_action():
		return
def _preset_loading_action():
	_load_preset_loaders()
	_flag_preset_loaders_isloaded()

def load_world_policy_preset(for_ws=get_world_size()):
	_preset_loading_action()
	if for_ws not in _universal_delta_moves_dict:
		loader_func = _universal_world_policy_loaders[for_ws]
		world_policy = loader_func()
		_universal_delta_moves_dict[for_ws] = world_policy
		return world_policy
	return _universal_delta_moves_dict[for_ws]

# =====================================================================
#						  Preset Computing
#		    debug -> also how the world policies were generated
# =====================================================================
# Returns (delta_moves, distances) for a world of width ws, both as lists.
# Not used by m_cache. It shares the cache with load_world_policy_preset(), so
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
