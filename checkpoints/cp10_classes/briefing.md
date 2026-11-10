# Checkpoint 10 - Creatures and Sonar

**Module 10: Classes and Object-Oriented Programming**
**Concepts:** classes and objects, `__init__` and `self`, attributes, methods, `__str__`, lists of objects, designing classes

---

## The story so far

Since Checkpoint 7 a creature has been a tuple, `(x, depth, speed)`, and the code that works on it has lived off by itself in separate functions: `distance_to_creature`, `update_creatures`, `draw_creatures`. Every one of those functions had to know how a creature is laid out and take the creature in as an argument. That style is called **procedural** programming. The data is in one place and the code is in another.

This week they move together. A **class** describes a kind of thing, and an **object** is one of them. A `Creature` object holds its own `x`, `depth`, `speed`, and species, and it has methods that work on those values: it can measure its distance to the sub, move itself, and draw itself. What used to be `distance_to_creature(sub, creature)` becomes `creature.distance_to(sub)`. This is **object-oriented** programming.

Two things change in the game:

- **Every species has its own look.** Each creature knows its `kind`, the three-letter code from Checkpoint 9, and passes it to the engine when it draws. A Glass Jelly, a Lure Angler, and a Leviathan no longer look alike.
- **A quiet sub hears farther.** The sonar becomes a `Sonar` object that remembers how long the sub has been sitting still. Stop moving for a few seconds and the sonar's reach grows by up to 50 percent. A dim ring on the screen shows how far you can hear right now.

### Why these two classes?

Designing with classes starts with the question "what are the things in this program, what do they know, and what can they do?" A creature knows its position, speed, and species, and it can move, measure a distance, and draw itself. The sonar knows how long the sub has been still, and it can say how far it hears. Each of those is a good class because the data and the code that uses it belong together. The provided `Game` class in `main.py` is a third example. It holds everything the game remembers from frame to frame. You don't write it, but it is worth reading as a worked example of a class.

### A note about last week's code

Checkpoint 7's tuple functions are gone from this file, because they are now `Creature` methods, and Checkpoint 9's `census` and `scan_creatures` have been rewritten to use `Creature` objects. That means your old versions of those two won't paste in. The carried-over reference versions at the bottom of `main.py` already work with your `Creature` class. The ideas are the ones you already wrote, and the new versions read `creature.kind` instead of looking inside a tuple. Everything from Checkpoint 8 and earlier still pastes in as before.

---

## What to do

Open `main.py`. Fill in the bodies of everything between `BEGIN YOUR CODE (Checkpoint 10)` and `END YOUR CODE`: the `Creature` class, the `Sonar` class, and `spawn_creatures`. The `class` and `def` lines and docstrings are already written. Don't change them, or the constants above them.

> `frame()` and the `Game` class are provided. Each frame, `frame()` moves your creatures with `creature.update`, draws them with `creature.draw`, updates your `Sonar`, and asks it how far it hears. You don't need to add any calls yourself.
>
> Below `frame()` are **carried over** sections with reference versions of Checkpoint 9's seven functions, then Checkpoints 8, 6, 5, 4, 3, and 2. If you did those checkpoints, paste your own versions in over the references, except `census` and `scan_creatures` as described above.

### The `Creature` class

#### 1. `__init__(self, x, depth, speed)`

Builds the creature. Store the three arguments as attributes `self.x`, `self.depth`, and `self.speed`. Then set a fourth attribute, `self.kind`, to the creature's species code. You already wrote the function that finds it, `species_for` from Checkpoint 9.

#### 2. `distance_to(self, sub)` - returns a float

The straight-line distance in meters from this creature to the sub, with depth counted. This is Checkpoint 7's `distance_to_creature`, written as a method: the creature is `self`, so its position is `self.x` and `self.depth`.

#### 3. `update(self, seconds)` - void

Moves the creature sideways: `x` changes by `speed` times `seconds`. Depth and speed stay the same. This changes the creature itself, so there is nothing to return.

#### 4. `draw(self, screen, sub)` - void

Draws the creature, the way Checkpoint 7's `draw_creatures` drew one. Find its screen position with `engine.world_x_to_screen` and `engine.world_y_to_screen`. It faces right (`1`) when its speed is `0` or more and left (`-1`) when its speed is negative. Then call `engine.draw_creature(screen, pos, facing, self.kind)`. The `kind` is what gives each species its own look.

#### 5. `__str__(self)` - returns a string

A short description like `"SQD at 200 m, 3.0 m/s"`: the kind, the depth rounded to a whole number, and the speed with one decimal. Python calls `__str__` whenever the object is turned into text, with `print(creature)` or `str(creature)`. The game uses it for a `TRACKING` line on the screen.

### The `Sonar` class

#### 6. `__init__(self, base_range_m)`

Stores the argument as `self.base_range_m` (how far the sonar reaches at full power). Then set `self.still_seconds` to `0.0` (how long the sub has been still) and `self.last_x` and `self.last_depth` to `None` (where the sub was at the last update, which doesn't exist yet).

#### 7. `update(self, sub, seconds)` - void

Called once a frame. If there is a last position and the sub has moved less than `STILL_MOVE_M` since then (straight-line, depth counted), add `seconds` to `still_seconds`. If it moved farther, set `still_seconds` back to `0.0`. Either way, remember the sub's current `x` and `depth` for next time. The very first call has no last position, so it adds nothing.

#### 8. `range_m(self, power)` - returns a float

How far the sonar reaches right now, in meters. At full power (`100`) with no quiet time it is `base_range_m`, and it scales with the battery, so power `50` gives half as much. Sitting still adds a bonus on top: the reach grows evenly from +0% with no quiet time to `+QUIET_BONUS` at `QUIET_SECONDS`, then stops growing. With a base of `120` m and power `100`, 3 seconds of stillness gives `150` m, and 6 or more gives `180` m.

### The function

#### 9. `spawn_creatures(sub, count)` - returns a list

Checkpoint 7's `spawn_creatures` with one change: each new creature is a `Creature` object instead of a tuple. Everything else is the same. If you wrote it in Checkpoint 7, you are changing one line.

---

## Try it

Run `python main.py`. Dive and look around. Each species now has its own look, so you can tell what is out there before the scanner identifies it. A `TRACKING` line under `NEARBY` describes the nearest creature your sonar can hear, using your `__str__`.

Then stop moving for a few seconds. The left side shows `SONAR RANGE` and, once you have been still for a moment, a `QUIET BONUS`. A dim ring on the screen shows how far you can hear, and it grows as you sit still. Move again and it snaps back. Creatures that were just out of range come into range when you hold still, so being quiet pays off.

---

## Done when

`python check.py` prints **25 / 25** (100 points). It checks:

- `Creature` stores `x`, `depth`, `speed`, and `kind` (found with `species_for`), measures the distance to the sub with depth counted, moves with `update`, and keeps its own values separate from other creatures
- `str(creature)` gives the text in the right format, rounded the right way
- `Creature.draw` calls `engine.draw_creature` with the right position, the right facing, and the kind
- `Sonar` starts with the right values, counts still seconds, resets when the sub moves in either direction, ignores movement smaller than `STILL_MOVE_M`, and scales its range with both the battery and the quiet bonus, up to the cap
- `spawn_creatures` returns the right number of `Creature` objects, starting off to either side of the sub, within the depth and speed limits

Submit `main.py` to Canvas. `check.py` runs the same checks the grader uses.

---

## Hints

- A class is a blueprint, and `Creature(10.0, 200.0, 3.0)` builds one object from it by running `__init__`. Every method's first parameter is `self`, the object the method was called on. You don't pass it in yourself: `creature.update(2.0)` gives `update` the creature as `self` and `2.0` as `seconds`.
- Attributes are made by assigning to `self` inside `__init__`: `self.x = x`. Methods read them with `self.x` and change them with `self.x += 1` or `self.x = 5`. Without `self.` you are using an ordinary local variable that disappears when the method ends.
- Every object has its own copy of its attributes. Changing one creature's `x` doesn't touch any other creature's.
- A method that changes the object, like `update`, usually has nothing to return. A method that answers a question, like `distance_to`, returns the answer.
- A method can call another function you have already written. `__init__` can call `species_for`, and a method can use the module's constants such as `STILL_MOVE_M`.
- `distance_to` is the same math as Checkpoint 7. Only where the numbers come from changes: the creature's position is `self.x` and `self.depth`, and the sub's is `sub.x` and `sub.depth`.
- `__str__` returns the text, it doesn't print it. The format specifiers `:.0f` and `:.1f` from earlier checkpoints give the whole-number depth and the one-decimal speed.
- For `Sonar`, `None` means "no value yet". `self.last_x is not None` tests whether there is a last position.
- In `range_m`, work out what fraction of the quiet time has passed (`still_seconds / QUIET_SECONDS`), keep it from going above `1.0`, and use it to scale the bonus.
- A good order: `Creature.__init__` first, since everything else needs it, then `distance_to`, `update`, and `__str__`, then `spawn_creatures`, then `draw`, then `Sonar`. Run `python check.py` after each one.

## If you're stuck / joining late

The carried-over sections at the bottom of `main.py` already have working versions of Checkpoints 2 through 9, so you don't need those files. Do the `SETUP.md` setup if you haven't, then write the two classes and the function here.
