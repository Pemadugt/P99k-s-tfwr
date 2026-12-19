# Tick-Optimizing.md

Code writing style guidelines to reduce tick count charges. Commonly refactor code blocks to achieve low-tick algorithm cost in a program.

<img
  src="__Gitcache__/GAME_THUMBNAIL_MAIN_header.jpg"
  width="100%"
/>

**Context / Manifesto**: In the game *The Farmer Was Replaced*, ticks are used to measure how long a program takes to execute for both efficiency measurement and competitive purposes. The runtime is not only determined by the game's `builtins` but also **how the code was written**.

To achieve low tick count programs, these guidelines provide verified coding tricks to reduce the tick costs in the game through restructuring code structures, optimizing operations with good/bad examples for easy comparison along with explicit explaination.

## Content Overview

- [**1. Getting Started: Writing A Better If Statements**](#1-getting-started-writing-a-better-if-statements)
    - [How the game processes `if` statements.](#how-the-game-processes-if-statements)
    - [Implementing short-circuit evaluation by removing the `and` `or` boolean operators.](#implementing-short-circuit-evaluation-by-removing-and-or-boolean-operators)
        - [A. Traversing the field to check that all pumpkins are fully merged and ready to harvest.](#a-traversing-across-the-field-to-tell-if-all-the-pumpkins-on-the-field-are-fully-merged-and-ready-to-harvest)
        - [B. Another explicit example of short-circuit evaluation without `and` / `or`.](#b-another-explicit-example-of-implementing-short-circuit-evaluation-in-the-game-removing-the-and-and-or-boolean-operators)
    - [Concluded methodology for Writing a better `if` statements.](#concluded-methodology-on-writing-a-better-if-statements)
        - [Step by step to implement _Short-circuit evaluations_ and its variations.](#step-by-step-to-implement-short-circuit-evaluations-and-its-variations)
        - [Alternative ways of writing if statements.](#alternative-ways-of-writing-if-statements)
- [**2. Repeating Actions For A Purpose**](#2-repeating-actions-for-a-purpose)
    - [Avoiding unnecessary checks during loops, based on the nature of the purpose and `builtins` features.](#avoid-unnecessary-checks-during-loops-based-on-the-nature-of-the-purpose-and-builtins-features)
    - [Being confident in doing non-validated actions.](#being-confident-in-doing-non-validated-actions)
- [**3. Understanding Fundamental Game Builtins**](#3-understanding-fundamental-game-builtins)
    - [Mastering planting crops: `plant(entity)`.](#mastering-planting-crops-plantentity)
    - [Watering tiles more efficiently: `use_item(item, n=1)`.](#watering-tiles-more-efficiently-use_itemitem-n1)
- [**4. Working With Immutable Precomputes**](#4-working-with-immutable-precomputes)
    - [Precomputes are very useful, but have you stored them efficiently?](#precomputes-are-very-useful-but-have-you-them-stored-efficiently)
    - [Duplicated & nested tuple precomputes.](#duplicated--nested-tuple-precomputes)
    - [Compling `for` loops and helper functions to knit everything up.](#compling-for-loops-and-helper-functions-to-knit-everything-up)
- [**5. Cutting Down Code Size While Preserving Logic**](#5-cutting-down-code-size-while-preserving-logic)
- [**6. Deeper Zero-tick Tricks by const arch \***](#6-deeper-zero-tick-tricks-by-const-arch-)
    - [Particularly cheap operations.](#particularly-cheap-operations)
    - [Tuples are cheap.](#tuples-are-cheap)
    - [Function Calls.](#function-calls)
    - [String conversions.](#string-conversions)
- [**7. Miscellaneous - Conclusion**](#7-miscellaneous---conclusion)
    - [The cost of `pass`, `continue`, `return` and `_ = None`.](#understanding-the-cost-of-pass-continue-return-and-_--none-in-the-game)
    - [Caching reusable data.](#caching-reusable-data)
    - [Negative indexing.](#negative-indexing)
    - [Binding subtraction cost under `range()`.](#binding-subtraction-cost-under-range)
    - [Setting up "first time" processing properly.](#set-up-initialization-properly-for-first-time-processing)
    - [Default-argument functions in-game.](#default-argument-functions-in-game)
    - [Building a custom `wait_tick` function.](#building-a-custom-wait_tick-function)
- [**Conclusion**](#conclusion)
- [**Glossary**](#glossary)

## 1. Getting Started: Writing A Better If Statements
### How the game processes if statements.

```python
# Keeps evaluating the rest statments after the first False
if True and False and False and False: # 4 ticks
    pass
```

Why does this matter for optimizing code written in the game?

Unlike real python, the game's coding language is not actually 100% python but an implementation of it. Therefore, there's no such a thing like [Short-circuit evaluation](https://en.wikipedia.org/wiki/Short-circuit_evaluation) implemented in the game, making it continuously evaluate the remaining statements after a falsy statement, which is increasing ticks and should stop evaluating already to be optimized.

---

### Implementing Short-circuit evaluation by removing `and` `or` boolean operators.

Implementing a "*Short-circuit evaluation*" to code in game using only `if` `elif` `else`, with prioritized statements can be especially useful when a condition involves expensive function calls or an operation that could fail under certain circumstances.

To make it clear, Imagine them as functions that take several ticks to validate and return either `Truthy` or `Falsy` values and then use It's returned value as a statement, putting that function on top of the cheaper if checks can waste ticks when the below statements are falsy. Therfore if a function like that is used, make sure to put the longest call-time ones at the end of the nested if statements so It'll always worth calling.

When we want to evaluate multiple statements to steer the algorithm branch, the prerequisite statement must always be evaluated first and then slowly evaluate the nested, deeper statements.

<details>
<summary>Show implementation details</summary>

#### A. Traversing across the field to tell if all the pumpkins on the field are fully merged and ready to harvest:

<details>
<summary>show implementation A</summary>

```python
target_pumpkin = 50000
world_range = range(get_world_size())

def watering_helper():
    if get_water() < 0.7:
        amount = min(num_items(Items.Water), 4)
        if amount:
            use_item(Items.Water, amount)

def till_plant_pumpkins():
    for x in world_range:
        for y in world_range:
            till()
            plant(Entities.Pumpkin)
            watering_helper()
            move(North)
        move(East)

def replant_pumpkins():
    for x in world_range:
        for y in world_range:
            plant(Entities.Pumpkin)
            watering_helper()
            move(North)
        move(East)

def verify_pumpkin_merged():
    fully_merged = True
    for x in world_range:
        for y in world_range:
            # Dead pumpkin
            if plant(Entities.Pumpkin):
                watering_helper()
                fully_merged = False
            # Still growing or dead
            elif not can_harvest():
                watering_helper()
                while not can_harvest():
                    # Could be dead immidietly after matured;
                    # so guard again with plant()
                    if plant(Entities.Pumpkin):
                        fully_merged = False
                        break
            move(North)
        move(East)

    return fully_merged

if num_items(Items.Pumpkin) < target_pumpkin:
    till_plant_pumpkins()
    while not verify_pumpkin_merged():
        continue
    harvest()

    while num_items(Items.Pumpkin) < target_pumpkin:
        replant_pumpkins()
        while not verify_pumpkin_merged():
            continue
        harvest()
```

</details>
<br>

---

#### B. Another explicit example of implementing short-circuit evaluation in the game removing the `and` and `or` boolean operators:

<details>
<summary>show implementation B</summary>  

```python
# Only plant carrot when current position is exactly at (5, 3) with robust statement evaluations.

# Let's say we want to wait until detected crop is harvestable;
# Will be used multiple times so wrapping into a function keeps the code organized.
def occupy_check():
    # Detects if there is any plants in the tile:
    occuptant = get_entity_type()
    if occuptant:
        if not can_harvest():
            # paying 200 ticks to water is
            # sometimes better than doing nothing
            if get_water() < 0.7:
                amount = min(num_items(Items.Water), 4)
                if amount:
                    use_item(Items.Water, amount)
            while not can_harvest():
                continue
        harvest()
        # occuptant can also optionally be returned with 0 tick cost;
        # Its a truthy value:
        return occuptant
    # Nothing was here; return immidietly:
    else:
        return False

# Only cost an if check to quickly evaluate if the rest statements
# is worthy to slowly get deeper evaluations or not.
if get_pos_x() == 5:
    if get_pos_y() == 3:

        # This assumes we have enough hay and wood to plant carrot.
        # Failed to plant: Means the Ground isn't Grounds.Soil;
        # a ground that carrot can't be planted on;
        # or is occupied by other plants:
        if not plant(Entities.Carrot):
            # One get_ground_type call caches the result;
            # for the rest of the evaluations:
            ground_type = get_ground_type()

            # Type is tillable or;
            # Either Grounds.Loam or Grounds.Perlite no till needed;
            # or any other type that can't be tilled:
            if not ground_type == Grounds.Soil:

                # Assume Grounds.Dirt is the most common case here:
                if ground_type == Grounds.Dirt:
                    # No plants can be planted on here.
                    # so till to turn it to Grounds.Soil
                    # and stop checking immediately.
                    till()

                # Second case: Also common but less:
                elif ground_type == Grounds.Grassland:
                    occupy_check()
                    till()

                # More uncommon cases but still important.
                # Grounds.Loam can have carrot planted on;
                # without having to till:
                elif ground_type == Grounds.Loam:
                    occupy_check()

                # Grounds.Rock or whatever that can't have carrot on.
                # The most expensive case:
                else:
                    dig()
                    place(Grounds.Dirt)
                    till()

            # Special case;
            # Tile is a Grounds.Soil but may be occupied:
            else:
                occupy_check()

            # Mission completed:
            plant(Entities.Carrot)
```

</details>
<br>

Why replacing `and` `or` logical operators with only conditional operators works?

Instead of using `and` `or` boolean operators which don't have _Short-circuit evaluation_ implemented in the game, we can use nested `if` `elif` `else` to rewrite as conditional control flow instead. It'd just cost the same as using `and` `or` when all statements pass while also stop evaluating the rest statements if the current evaluation went falsy which is exactly the how _Short-circuit evaluation_ works.

---

### Concluded methodology on Writing a better If statements.

Not very good to use commonly in-game:
```python
if statement1 and statement2 and statement3 and statement4:
    action()

if statement1 or statement2 or statement3 or statement4:
    action()

if (statement1 and statement2) or statement3 or statement4:
    action()
...
```

#### Step by step to implement _Short-circuit evaluations_ and its variations

Determine statements importance priority:
```python
# Most important statements - The prerequisite, usually the least common statement that can become truthy and should be evaluated first
statement1
# less important but still needed
statement2
# less important than statement2
statement3
# less than statement 3
statement4
...
```

Rewriting `and`'s with nested `if`'s:
```python
if statement1:
    if statement2:
        if statement3:
            if statement4:
                action()
```

Rewriting `or`'s boolean operator with `if` `elif`'s:
```python
if statement1:
    same_action() 
elif statement2: 
    same_action()
elif statement3:
    same_action()
elif statement4:
    same_action()
```

---

**Combining `and` `or` boolean operators:**

You can combine multiple `and` and `or` boolean operators using nested `if` statements.

```python
if statement2:
    if statement3:
        if statement4:
            same_action()
        elif statement1:
            same_action()
    elif statement1:
        same_action()
elif statement1:
    same_action()
```

You can also control which condition gets evaluated first by placing it in the first if statement. This is particularly useful for avoiding yet unnecessary evaluations through **short-circuit evaluation**.

For example, if `statement1` is evaluated first:

```python
if statement1:
    same_action()
elif statement2:
    if statement3:
        if statement4:
            same_action()
```

Both approaches above are logically equivalent to writing the conditions directly using Python's logical operators:

```python
if statement1 or (statement2 and statement3 and statement4):
    same_action()
```

**Note:** Python evaluates conditions from left to right and uses short-circuit evaluation:

- `or` stops when it encounters a `True` operand.
- `and` stops when it encounters a `False` operand.

This means the order of conditions can matter when you want to avoid unnecessary evaluations.

---
#### Alternative ways of writing if statements:

Alternative baddie, musical taste or lifestyle exists and so are ways to rewrite them alternatively. We can also use `not` to write multi-conditioned if statements alternatively.
```python
# statement1 and statement2
if not statement1:
    statement1_is_falsy = True
    statement2_is_falsy = None
elif statement2:
    statement1_is_falsy = False
    statement2_is_falsy = False
    action()

# statement1 or statement2
if not statement1:
    if statement2:
        statement1_is_falsy = True
        statement2_is_falsy = False
        action()
    else:
        statement1_is_falsy = True
        statement2_is_falsy = True
else:
    statement1_is_falsy = False
    statement2_is_falsy = None
    action()

# mixed, naugthy alternative
# if (statement1 and statement2) or statement3:
if not statement1:
    if not statement3:
        statement1_is_falsy = True
        statement2_is_falsy = None
        statement3_is_falsy = True
    else:
        statement1_is_falsy = True
        statement2_is_falsy = None
        statement3_is_falsy = False
        action()

elif not statement2:
    if not statement3:
        statement1_is_falsy = False
        statement2_is_falsy = True
        statement3_is_falsy = True
    else:
        statement1_is_falsy = False
        statement2_is_falsy = True
        statement3_is_falsy = False
        action()

else:
    statement1_is_falsy = False
    statement2_is_falsy = False
    statement3_is_falsy = None
    action()
```

After all when doing this, the only trade-off I can see is that It's harder to write, read and makes the code longer in lines in some cases.

</details>

## 2. Repeating Actions For A Purpose
### Avoid unnecessary checks during loops based on the nature of the purpose and `builtins` features.

For example, your *purpose* is to look for `Grounds.Clay` by digging `dig()` straight down to `plant(Entities.Rice)` from y = 0.

A common unoptimized approach would look as follows:

```python
# This approach is adding 2 ticks ahead to the program every time for validating dig calls.

# A tick for the while loop check, get_ground_type() and the != operator.
while get_ground_type() != Grounds.Clay:
    dig()
plant(Entities.Rice)
```

Instead, the optimized approach is based on the properties of `Entities.Rice` that needs `Grounds.Clay` to grow on and the game's built-in `plant()` feature:

```python
# plant() returns False when failed to plant Entities.Rice;
# (costs 1 tick) which means the tile is not Grounds.Clay;
# or is occupied but that case doesn't happen here. 
# Returns True otherwise if it succeeded (costs 200 ticks).

# Can be optimized with while not planted loop which is only 2 ticks in total for every iteration:
# a tick for while loop and plant() if it failed.

# will automatically plant rice when the ground is clay and not occupied also exiting the loop.
while not plant(Entities.Rice):
    dig()
```
Step by step on getting minimum operations based on the nature of purpose:  
 1. Identify the purpose and its conditional requirements.
    - *E.g: `plant(Entities.Rice)` needs `Grounds.Clay` to grow on.*
 2. List current approach by listing all operations, `builtins` call and tell what each does.
  3. Analyze current approach to find out potential shortcuts and perform optimizations.


### Being confident in doing non-validated actions.

When a sequence of action is verified for behaving correctly on certain situations, perform the ordered actions without validating anything.

For example, `Grounds.Clay` can only spawn when `y` is below `-15`. So having the first 15 `dig()`'s called when finding clay from `y = 0` is guarenteed safe to do and will never accidently remove any `Grounds.Clay` atleast in the case you have unlocked them in the game.

```python
# Clay always spawn with y <= -16 so first 15 digs doesn't need to check.
def optimized_clay_finder_from_fresh_world():
    clear() # Resets the world and get the drone to (0, 0)
    dig() # y = -1
    dig() # y = -2
    dig() # y = -3
    dig() # y = -4
    dig() # y = -5
    dig() # y = -6
    dig() # y = -7
    dig() # y = -8
    dig() # y = -9
    dig() # y = -10
    dig() # y = -11
    dig() # y = -12
    dig() # y = -13
    dig() # y = -14
    dig() # y = -15

    # When validation is required
    while not get_ground_type() == Grounds.Clay:
        dig()
```

So performing precomputed actions in a verified situation can also help saving ticks, which is important especially for tasks that repeats. However, the trade-off is sometimes accuracy when the situation is miscalculated and weighing between validating and non-validated actions is crucial.

There are many implementation possibilities using similar pattern like this such as moving and harvesting crops when the moving path is fixed and crops are ready to harvest by the time the drone arrives.

## 3. Understanding Fundamental Game Builtins

Since optimizing operation tickcounts only helps to reduce a small portion of the total runtime, understanding the game's `builtins` function concept is the most important thing to be mastered after all. Sometimes strategic approach can already be maximized but there are still some possibilities for a small room that can be optimized. This article will cover up some fundamental `builtins` function explanations to support [Avoid unnecessary checks](#2-repeating-actions-for-a-purpose) breakthrough.

### Mastering planting crops: `plant(entity)`.  

From the game's documentation:

```
Spends the cost of the specified entity and plants it under the drone.
It fails if you can't afford the plant, the ground type is wrong or there's already a plant there.

returns True if it succeeded, False otherwise.

takes 200 ticks to execute if it succeeded, 1 tick otherwise.
```
That means using `if not plant(entity):` covers the three failure cases as the document has mentioned. Inside the `if` block, we can implement [nested conditional statements](#1-getting-started-writing-a-better-if-statements) to optimally operate on each individual cases.

A commonly used optimization approach using what `plant(entity)` returns to detect dead pumpkins for instance:
```python
# A section exracted from earlier articles
for x in world_range:
    for y in world_range:
        # Dead pumpkin:
        # Why this detects a dead pumpkin?
        # - Dead pumpkins can be automatically removed by plant();
        # when another entity is planted. In this case what we want to do is;
        # replant the tile with a new pumpkin.

        # plant() returned True which makes the if statment truthy;
        # if a dead pumpkin was there and is removed, plant(Entities.Pumpkin) plants;
        # a new pumpking and do strategic operations.

        if plant(Entities.Pumpkin):
            watering_helper()
            fully_merged = False
        ...
```
---
### Watering tiles more efficiently: `use_item(item, n=1)`.

From the game's documentation:
```
use_item(item, n=1) 
Attempts to use the specified item n times. Can only be used with some items including Items.Water, Items.Fertilizer.

returns True if an item was used, False otherwise.

takes 200 ticks to execute if it succeeded, 1 tick otherwise.

example:
use_item(Items.Fertilizer)
```

That second argument is especially useful for watering dry tiles:

```python
# Bad.
while not get_water() >= 1:
    if num_items(Items.Water):
        use_item(Items.Water)
    else:
        break

# Good, direct one-time call, guards num_items(Items.Water) and use all remaining water buckets when it's less than 4.

# expected is limiting how many bucket to use that makes;
# the sum of current water level and the added amount never pass its value.
def wet(expected = 1.24, water_level=get_water()):
    amount = min(num_items(Items.Water), (expected - water_level) // 0.25)
    if amount > 0:
        use_item(Items.Water, amount)

wet(1.24) # --> use_item(Items.Water, 4) if get_water() == 0

# Or can be simplified as
use_item(Items.Water, 4)
# Assume having enough water buckets, will not use otherwise and can be wasteful
```
###### -- _Temporary end of the article as it will be continued as my experience with the game._ --
<br>

## 4. Working With Immutable Precomputes
### Precomputes are very useful but have you them stored efficiently?

<br>

An example of a stored precomputed snake moving path in an 8x8 world:
```python
# Costs 1 + len(list) ticks to initialize
snake8_list = [
    North,North,North,North,North,North,North,East,
    South,South,South,South,South,South,South,East,
    North,North,North,North,North,North,North,East,
    South,South,South,South,South,South,South,East,
    North,North,North,North,North,North,North,East,
    South,South,South,South,South,South,South,East,
    North,North,North,North,North,North,North,East,
    South,South,South,South,South,South,South
]

# Only 1 tick regardless amount of values.
snake8_tuple = (
    North,North,North,North,North,North,North,East,
    South,South,South,South,South,South,South,East,
    North,North,North,North,North,North,North,East,
    South,South,South,South,South,South,South,East,
    North,North,North,North,North,North,North,East,
    South,South,South,South,South,South,South,East,
    North,North,North,North,North,North,North,East,
    South,South,South,South,South,South,South
)

for direction in snake8_list:
    action()
    move(direction)
action()

clear() # Refresh the world

for direction in snake8_tuple:
    action()
    move(direction)
action()
```
Both the two `for` loops is working exactly the same. The only difference is that how they are stored and whether either can be mutated at runtime:
- Storing non-changing precomputes in a list is a terrible approach, the tick cost grows by `1 + len(list)` ticks and by storing like that, it adds up significant ticks added to the program.
- Storing immuntable precomputes in tuple(s) on the other hand is a better approach because initializing a tuple only costs 1 tick regardless of how many values are inside of it. That means a tuple can hold as many data as you want while initializing it still only costs 1 tick.
---
### Duplicated & Nested tuple precomputes.

Sometimes a flat tuple isn't enough for storing a variying amount of similar precomputes. We can once initialize every duplicated components getting it cached and reuse them everywhere in the root tuple.

 This example initializes duplicated tuples many times across the root tuple table which adds up ticks:
```python
# Bad approach
size8_table_directions_policy = (
    (),
    ((East,North),),
    ((East,North),(East,North)),
    ((East,North),(East,North),(East,North)),
    ((East,North),(East,North),(East,North),(East,North)),
    ((West,South),(West,South),(West,South)),
    ((West,South),(West,South)),
    ((West,South),)
)
```

A better approach is to find out the pattern of duplication, initialize them only once and reuse it across the precomputes:
```python
# Good and better approach

# Initialize and cache the duplicates
east_north = (East, North)
west_south = (West, South)
# Reuse across precomputes
size_8_table_directions_policy = (
    (),
    (east_north,),
    (east_north, east_north),
    (east_north, east_north, east_north),
    (east_north, east_north, east_north, east_north),
    (west_south, west_south, west_south),
    (west_south, west_south),
    (west_south,),
)
```
The code below is designed to use the corresponding table to go to anywhere on the field in the shortest path using precomputed directional table lookups:
```python
def move_to(destination_coordinate, from_coordinate):
    dx, dy = destination_coordinate
    fx, fy = from_coordinate
    for dir_x,_ in direction_table[dx - fx]:
        move(dir_x)
    for _,dir_y in direction_table[dy - fy]:
        move(dir_y)
    return destination_coordinate

# Calling exaple:
current_coordinate = get_pos_x(), get_pos_y()
for coordinate in traverse_list:
    current_coordinate = move_to(coordinate, current_coordinate)
    some_action()
```
---
### Compling `for` loops and helper functions to knit everything up.

This is heavily a sacrificial runtime optimization method and only recommended to do with code generation tools or with LLMs cautiously.

Why it's a method? - Initializing `for` loops, defining `def` both cost ticks but repeating builtin function calls, code blocks doesn't cost anyhing for initialization. That means we can avoid using `for` loops and helper functions to save some ticks by compiling the loop, replacing function calls directly with its code inside with some modification if needed.

For instance, compiling a `for` loop that moves along a precomputed path:

Initialize the precomputed path once and looping over it is good, but writing out the raw `move()` calls is faster still.
```python
path = (North, North, East)
world_profiles = dict()

def get_current_position():
    return get_pos_x(), get_pos_y()

def attempt_sunflower():
    tile = get_current_position
    if not plant(Entities.Sunflower):
        till()
        if not plant(Entities.Sunflower):
            world_profiles[tile] = get_entity_type()
            return
    world_profiles[tile] = Entities.Sunflower

def move_path_sunflower():
    for direction in path:
        attempt_sunflower()
        move(direction)
    attempt_sunflower()
```

Compiled version of the loop above:
```python
def move_path_sunflower():
    tile = get_pos_x(), get_pos_y()
    if not plant(Entities.Sunflower):
        till()
        if not plant(Entities.Sunflower):
            world_profiles[tile] = get_entity_type()
        else:
            world_profiles[tile] = Entities.Sunflower
    else:
        world_profiles[tile] = Entities.Sunflower
    move(North)

    tile = get_pos_x(), get_pos_y()
    if not plant(Entities.Sunflower):
        till()
        if not plant(Entities.Sunflower):
            world_profiles[tile] = get_entity_type()
        else:
            world_profiles[tile] = Entities.Sunflower
    else:
        world_profiles[tile] = Entities.Sunflower
    move(North)

    tile = get_pos_x(), get_pos_y()
    if not plant(Entities.Sunflower):
        till()
        if not plant(Entities.Sunflower):
            world_profiles[tile] = get_entity_type()
        else:
            world_profiles[tile] = Entities.Sunflower
    else:
        world_profiles[tile] = Entities.Sunflower
    move(East)

    tile = get_pos_x(), get_pos_y()
    if not plant(Entities.Sunflower):
        till()
        if not plant(Entities.Sunflower):
            world_profiles[tile] = get_entity_type()
        else:
            world_profiles[tile] = Entities.Sunflower
    else:
        world_profiles[tile] = Entities.Sunflower
    # ... lenght grows by action * loops/precomputes lenght
```

The compiled approach saved a `for` loop initialization cost which is a tick everytime that `move_path_sunflower` is called. However the code length grows a lot by the loop length times whatever you are doing for each iteration. This method is especially helpful when the compiled functions are called several times. A more clever approach can have whats duplicated wrapped into helper functions and then call them between sequencial actions, the best result is always a balanced approach.

## 5. Cutting Down Code Size While Preserving Logic
**Enum and builtins caching with argument binding.**

Sometimes, codes, [_compiled loops_](#compling-for-loops-and-helper-functions-to-knit-everything-up) and especially precomputes are getting really large with thousands of lines freezing the game when trying to get them loaded. My solution is to simply cut down on the amount of characters used in the code still preserving some readability by shortening and caching builtins function and Enums:
```python
# Enum caches
n = North
e = East
s = South
w = West

# Item examples
h2o = Items.Water
fert = Items.Fertilizer
hay = Items.Hay
wood = Items.Wood
power = Items.Power

# Entities examples
grass = Entities.Grass
bush = Entities.Bush
tree = Entities.Tree
carrot = Entities.Carrot

# Builtins shortening examples
c = clear
m = move
t = till
p = plant
gw = get_water
ge = get_entity_type
ch = can_harvest
use = use_item

# Argument bindings + Enum & Built-ins shortening cache
mn = n.m
me = e.m
ms = s.m
mw = w.m

p_hay = grass.p
p_tree = tree.p
p_bush = bush.p
p_carrot = carrot.p

# Calling argument bound functions & Shortened cached built-ins
c()
t()
p_carrot()
use(h2o, 4)

# Example on cutting down code-size for a large precomputed directional table.
# This method will also work great when combined with caching duplicated precomputes as mentioned before.
path = (
    w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, n,
    e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, n,
    w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, n,
    e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, n,
    w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, n,
    e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, n,
    w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, n,
    e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, n,
    w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, n,
    e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, n,
    w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, n,
    e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, n,
    w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, n,
    e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, n,
    w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, n,
    e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, n,
    w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, w, n,
    e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, e, 
    ...
)
```

For a more organized code especially with large precomputes and long-line functions, optionally ask for consent to split them into another code file and then import it to the main code. This would help on keeping the hard-coded sections out making the main code easier to manage.

## 6. Deeper Zero-tick Tricks by const arch *
### Particularly Cheap Operations.

There are some very helpfully cheap operations to become familiar with:
- variable assignment: 0 ticks
- static function call dispatch: 0 ticks
- tuple unpacking: 0 ticks
- list unpacking: 1 ticks
- tuple construction: 1 tick
- function definition: 1 tick
- dynamic function call dispatch: 1 tick
- wait_for: 1 tick
- str: 1 tick

Using some of these is best done via code generation: writing a program to output your program instead of writing tens of thousands of lines of code by hand.

---
### Tuples are cheap.
  
1 tick construction costs are amazing, and 0 tick destructuring even better. Sometimes the initialization costs of setting up a dictionary or something is worth it, but tuples will often be the default choice. They can also be used to create linked lists. These are particularly helpful for storing large amounts of precompute, which is useful on many leaderboards.

---
### Function Calls

Function calls are often free. However, there is sometimes a 1 tick overhead cost. Managing this is important. Sometimes, it's worth paying the 1 tick, but it's often best avoided.

- Built-in functions are always considered static, even when stored in a variable
- User defined functions are dynamic if they're being accessed through a variable or if they were defined in an if/for/while block
- Static functions on modules are treated as dynamic if the module has been stored in a variable

Built-in functions having no overhead for any call is very useful.

Defining a function costs 1 tick, the same price as calling a dynamic function, and it can then be called for free repeatedly. This can be done dynamically like so:

```python
def enable_watering():
    global maybe_water
    def maybe_water():
        if get_water() < WATER_CUTOFF:
            use_item(Items.Water, WATER_BATCH_SIZE)

def disable_watering():
    global maybe_water
    maybe_water = get_tick_count

def enable_tilling():
    global maybe_till
    maybe_till = till

def disable_tilling():
    global maybe_till
    maybe_till = get_tick_count

def plant_crop(crop):
    maybe_till() # always 0 overhead
    plant(crop)
    maybe_water() # always 0 overhead
```

Avoid defining functions directly in an if statement. Make an enable function instead, and call that:
```python
# Bad
if condition:
    global maybe_action
    def maybe_action(): # this function will be dynamic
        action()

# Good
def enable_action():
    global maybe_action
    def maybe_action(): # this function will be static
        action()

if condition:
    enable_action()
```
---

### String Conversions

String conversions are surprisingly cheap, and many operations take `ceil(len(str)/8)` ticks. This conveniently means that in many cases it is the exact same cost to look up a tuple as it is to convert it to a string and look that up. This is beneficial if the string can be used more than once, as the conversion cost is thus shared.
```python
pos = get_some_position()

action = action_lookup[pos] # tuple lookup is 2 ticks

key = str(pos)
action = action_str_lookup[key] # conversion is 1 tick, lookup is 1 tick
# key is now usable for other purposes
```
This can also be a cost savings in some cases when unrolling, since the strings may sometimes be hardcoded, saving 1 tick.

## 7. Miscellaneous - Conclusion
### Understanding the cost of `pass`, `continue`, `return` and `_ = None` in the game.

Choosing the right control flow statements in a program can become an advantage, because each one gets different tick costs and can only be used in some circumstances:
- `pass` is the most convenient one, It can be used in mostly all situations such as in a loop, if statements, placeholder for empty functions or even at Indentations. However, It's tick cost is 1 adding several ticks when run many times especially in a hot loop.
- `continue` on the other hand is used specifically inside loops to jump to the next iterations and as a placeholder for empty loops. Each `continue` costs nothing so it can be particulary useful on while loops to get a more accurate "waiting" break time.
- `return` is used to exit and/or return any values from a function. When a single value is returned it costs nothing, `return` costs the same as `return any_value` which is 0 tick. However when multiple values are returned It'll cost a tick `return v1, v2,..`, that 1 tick cost comes from constructing a tuple, [The Farmer Was Replaced operators cost](https://thefarmerwasreplaced.wiki.gg/wiki/Operation_Costs). Using `return` in an empty function as a zero-tick function can be useful for [function calls](#function-calls).

 - `_ = None` is not a control flow statement but just a _variable assignment_ which is free. This is a perfect replacement for `pass` if you want a zero-tick placeholder in loops, empty functions or in if statements.

 - **Implementation framework:**

 ```python
# A placeholder function that executes in 0 tick
def zero_tick():
    return

# A waiting for something loop
while not can_harvest():
    continue

# Variable assingment as a placeholder in empty if statements
# Also an alternative way to write nested if statements as mentioned
if not statement1:
    statement1_is_falsy = True
elif statement2:
    statement1_is_falsy = False
    action()

# Equivalent to
if statement1 and statement2:
    action()
```
---

### Caching reusable data.

In fact, caching reusable data is a common optimizing strategy that people are already using in ther codes, some examples could be caching a range in `for` loops:
```python
# Builds a dictionary map to profile every tile on the field;
# Accessed with str-converted keys.
ws = get_world_size()
world_range = range(ws)
world_profiles = dict()
for x in world_range:
    for y in world_range:
        tile = x, y
        key = str(tile)
        world_profiles[key] = None

# Access later
current_tile = get_pos_x(), get_pos_y()
key = str(current_tile)
tile_info = world_profiles[key]
```
- Note that this is not a reccomended way of getting any precomputes. For example, instead of building the computes at runtime, the `world_profiles` should be precomputed so It'll skip the expensive mapping step when the only cost is for initializing the `world_profiles` which is probably lower in comparison.

<br>

Another important thing to cache is caching reusable lookups and then use data unpacking methods to minimize additional lookups because it costs ticks for each lookup.
```python
coordinates = [(2,3),(3,4),(5,5),(9,4)]

# Not caching and unpacking reusable lookups
for i in range(len(coordinates)):
    x = coordinates[i][0]
    y = coordinates[i][1]
    quick_print("Trip:", i, "Going to:", coordinates[i])
    move_to(x, y)
    ...

# Better approach with minimized operation by caching;
# reusable lookups and perform tuple unpacking 
for i in range(len(coordinates)):
    coordinate = coordinates[i]
    x, y = coordinate
    quick_print("Trip:", i, "Going to:", coordinate)
    move_to(x, y)
    ...
```
---

### Negative Indexing.

Negative indexing allows you to access sequence elements by counting backward from the end.

- `-1`: Last element.
- `-2`: Second-to-last element.
- `-3`: Third-to-last element.

Example:

```python
crops = [
    Entities.Grass,
    Entities.Bush,
    Entities.Tree,
    Entities.Carrot
]

print(crops[-1])  # Entities.Carrot
print(crops[-2])  # Entities.Tree
print(crops[-3])  # Entities.Bush
```

Using Negative Indices with Slicing:

```python
numbers = [10, 20, 30, 40, 50]

print(numbers[-3:])   # [30, 40, 50]
print(numbers[:-1])   # [10, 20, 30, 40]
```

**Note:** Negative indexing only works with lists and tuples in the game. An indexing outside the valid range raises an `IndexError`.

---

### Binding subtraction cost under `range()`.  

`range(start:stop:step)` in python works exactly the same in the game and sometimes we can use that to avoid any extra subtraction cost.

Example:

```python
# Walks to the other edge of the field vertically from y = 0 without wrapping.

for _ in range(get_world_size(), 1, -1):
    move(North)
```

You might notice that `range(get_world_size(), 1, -1)` is the same as `range(get_world_size()-1)` in this case but it avoids the `-` operator which saves a tick everytime, very useful in many cases.

---

### Set up initialization properly for "first time" processing.

You might sometimes encounter special cases when processing something for the first time needs a special treatment. The common approach is to define a variable as a flag and use `if` statements to confirm. However that `if` statement and the flag variable can be removed by learning from [function calls](#function-calls), It helps solving the problem optimally.

An example of how to get a special treatment for processing for the first time:
```python
# Continuosly plant and harvest carrot

def set_initialized():
    global process_carrot
    def process_carrot():
        if not can_harvest():
            if get_water() < 0.7:
                water_buckets = num_item(Items.Water)
                if water_buckets:
                    use_item(Items.Water, min(water_buckets, 4))
            while not can_harvest():
                continue
        harvest()

        plant(Entities.Carrot)

# Acts as a On/Off switch which re-defines a function.
def initialize_uninitialize():
    global process_carrot
    def process_carrot():
        till()
        plant(Entities.Carrot)
        set_initialized()

initialize_uninitialize() # On / Initialize
while num_items(Items.Carrot) < target_amount:
    # if statment is gone, saving a tick every loop

    process_carrot() # Special treatment on first time call

initialize_uninitialize() # Off / Uninitialize
```

This would help cutting down ticks alot when processing something several times like `process_carrot()` did, that saves an if check every time which is a tick. However, sometimes It's not worth to do so when they are only called a few times.

---

### Default-argument functions in-game.

In Python, you can set a default-argument in a function to make it optionally take that argument or not. For instance:  
```python
def random_num():
    return random.randrange(1, 10)

def sum_ab(a: (int, float) = None, b: (int, float) = random_num()):
    if type(a) in (int, float) and type(b) in (int, float):
        return a + b
    else:
        print("[sum_ab] Missing or invalid arguments when summing.")
```
In Python, default arguments are evaluated once when the function is defined, not every time the function is called therefore, everytime you call `sum_ab(a)` without the second argument passed, the function will sum `a` with whatever value the `random_num` returns when `sum_ab` is defined so expecting to a get summed with a new random number is a wrong instinct. However in _The Farmer Was Replaced_, default args are evaluated everytime it's called which means when moving the example above to the game calling `sum_ab(a)` will actually sum it with a fresh randomized number.

A real implementation example in the game:
```python
# Table lookup move everywhere function
def move_to(dx, dy, fx=get_pos_x(), fy=get_pos_y()):
    for dir_x,_ in path4_policy[dx - fx]:
        move(dir_x)
    for _,dir_y in path4_policy[dy - fy]:
        move(dir_y)
```
**Note:** When defining default parameters, they must be defined on the rightmost side of all the parameters.
```python
# This one raises a SyntaxError because a non-default parameter follows a default parameter
def sum_abc(a=10, b=5, c):
    return a + b + c

# Valid
def sum_abc(a, b=10, c=5):
    return a + b + c
```
---
### Building a custom `wait_tick` function. 

Remember that `pass` cost a tick to execute in the game? We can also use that in a `for` loop to create a function to wait for the exact tick inputted. It can be particularly useful for `spawn_drone` synchronizations. However the down side of this function is that it can only wait for a minimum amount of `2` ticks.
```python
# Hangs the drone for a minimum amount of 2 ticks
def wait_tick(tick_count):
    # 1 tick for the for loop and range().
    for _ in range(tick_count, 2, -1):
        pass # 1 tick every execution

# You can also do something while waiting using game built-ins;
# that also cost a tick as a replacement for pass
def wait_tick_and_process_str(tick_count, obj):
    str_obj = None
    for _ in range(tick_count, 2, -1):
        str_obj = str(obj)
    # Returns the converted obj if tick_count > 2
    return str_obj
```

## Conclusion

This is so far for what I've gathered through observing how LLMs write their programs for _The Farmer Was Replaced_ along with other players over a combined total playtime of 400+ hours.

The primary purpose of this document is about pointing out several optimization portions and from that to highly inspire & follow from my examples to achieve a more optimized program to conquer all the leaderboard categories.

`Tick-Optimizing.md` Covers **7** core optimization concepts written by hand in which orders are based on its implementation possibility and popularity. [See Content Overview](#content-overview).

## Glossary

Terms used throughout this guide, in alphabetical order.

| Term | Definition / Understand as | Appeared at |
| --- | --- | --- |
| **Argument binding** | Attaching an argument to a function ahead of time so it can be called with no arguments. For example, `mn = n.m` lets `mn()` stand in for `move(North)`. | [Cutting Down Code Size While Preserving Logic](#5-cutting-down-code-size-while-preserving-logic) |
| **Builtins** | Functions provided by the game itself, such as `move()`, `plant()`, `till()` and `use_item()`, as opposed to functions you define with `def`. Builtins always count as static function calls. | [Understanding Fundamental Game Builtins](#3-understanding-fundamental-game-builtins) |
| **Caching** | Storing a value, a function or a lookup result in a variable once so it can be reused without being recomputed or looked up again. | [Caching reusable data](#caching-reusable-data) |
| **Code generation** | Writing a program that outputs your program, instead of writing thousands of lines by hand. It suits compiled loops and large precomputes. |  |
| **Compiled loop / unrolling** | Replacing a `for` loop with the raw repeated calls it would have made, such as writing out every `move()`. It saves the loop's initialization cost at the price of longer code. | [Compiling `for` loops and helper functions](#compling-for-loops-and-helper-functions-to-knit-everything-up) / [String conversions](#string-conversions) |
| **Control flow statement** | A statement such as `pass`, `continue` or `return` that decides where execution goes next. Each has its own tick cost. | [The cost of `pass`, `continue`, `return` and `_ = None`](#understanding-the-cost-of-pass-continue-return-and-_--none-in-the-game) |
| **Drone synchronization** | Timing several drones, spawned with `spawn_drone`, so their actions line up. | [Building a custom `wait_tick` function](#building-a-custom-wait_tick-function) |
| **Dynamic function call** | A function call that costs 1 extra tick everytime it is called. | [Function Calls](#function-calls) |
| **Entities, Grounds and Items** | The game's named constants for what grows on a tile (`Entities.Carrot`), what a tile's surface is (`Grounds.Clay`) and what you hold or spend (`Items.Water`). |  |
| **Enum** | A fixed named constant provided by the game, such as `North`, `Items.Water` or `Entities.Carrot`. |  |
| **Falsy / Truthy** | A value that counts as `False` (falsy) or `True` (truthy) when it is used as a condition. For example, `False`, `None` and `0` are falsy. |  |
| **Field (world, tile)** | The square grid the drone works on, made of individual tiles. The side length of the grid is `get_world_size()`. |  |
| **Flag variable** | A variable that records whether something has already happened, checked with an `if` each time. | [Set up initialization properly](#set-up-initialization-properly-for-first-time-processing) |
| **Hot loop** | A loop that runs many times, so any cost paid per iteration (such as a 1-tick `pass`) is multiplied. |  |
| **Immutable / Mutable** | Immutable data cannot be changed after it is created (tuples), while mutable data can be (lists). | [Working With Immutable Precomputes](#4-working-with-immutable-precomputes) |
| **Initialization cost** | The one-time tick cost of setting something up rather than using it, such as building a tuple, defining a function with `def`, or starting a `for` loop. |  |
| **Lookup table** | A tuple whose entries are fetched by index instead of computing the result, such as a table of moves indexed by distance. Some code examples call this a *policy*. | [Duplicated & nested tuple precomputes](#duplicated--nested-tuple-precomputes) |
| **Nested tuple (flat tuple, root tuple)** | A nested tuple contains other tuples, while a flat tuple contains only plain values. The root tuple is the outermost one. |  |
| **Non-validated action** | An action performed without first checking its precondition, because the situation was already verified to be safe. | [Being confident in doing non-validated actions](#being-confident-in-doing-non-validated-actions) |
| **Overhead** | Extra ticks paid for something other than the work itself, such as the 1 tick on a dynamic function call. |  |
| **Placeholder** | A statement that does nothing but keeps the syntax valid, such as `pass` (1 tick) or `_ = None` (0 ticks). | [Understanding the cost of ... in the game](#understanding-the-cost-of-pass-continue-return-and-_--none-in-the-game) |
| **Precompute** | A result calculated ahead of time and stored, usually hard-coded, instead of being computed while the program runs. | [Working With Immutable Precomputes](#4-working-with-immutable-precomputes) |
| **Purpose** | The goal an action sequence is meant to achieve. Knowing its requirements lets you drop redundant checks. | [Repeating Actions For A Purpose](#2-repeating-actions-for-a-purpose) |
| **Runtime** | The total time a program takes, measured in ticks or time. It depends on the game's `builtins` and also on how the code is written. |  |
| **Short-circuit evaluation** | Stopping the evaluation of a condition as soon as its result is known. `and` stops at the first falsy operand and `or` at the first truthy one. The game does not do this, so the guide recreates it with nested `if` `elif` and `else`. | [Getting Started: Writing A Better If Statements](#1-getting-started-writing-a-better-if-statements) |
| **Static function call** | A function call that costs no extra ticks. A call becomes dynamic, costing 1 tick, when the function is accessed through a variable, defined inside an `if`, `for` or `while` block, or lives on a module stored in a variable. | [Function Calls](#function-calls) |
| **Tick (tick cost, tick count)** | The game's unit for measuring how long a program takes to run. The tick cost of an operation is how many ticks it uses, and the tick count of a program is its total. Fewer ticks means a faster program. | [Operation costs (game wiki)](https://thefarmerwasreplaced.wiki.gg/wiki/Operation_Costs) |
| **Validation / Guard** | A check, usually an `if`, that confirms a condition before acting. A guard is a validation that protects the call after it. |  |

---

<br>

_Author: [pemadugt99k](https://github.com/settings/profile)_  
_Published on 19/12/2026 (DD/MM/YY)_  
_Last edited on 19/12/2026 (DD/MM/YY)_

<img
  src="https://avatars.githubusercontent.com/u/163869034?s=96&v=4"
  width="25%"
  height="25%"
  style="object-fit: fill;"
/>
