# Checkpoint 10 - Creatures and Sonar

**Module 10: Classes and Object-Oriented Programming**
**Concepts:** classes and objects, `__init__` and `self`, attributes, methods, `__str__`, lists of objects, designing classes

---

> **This briefing looks long, and that is on purpose.** Most of it is explanation, worked examples, and numbers to check your answers against, so you are never guessing what a step means. The list of things you actually write is short: it is the numbered headings under "What to do". Skim those first, and come back to the explanations when you get stuck.

## The story so far

Since Checkpoint 7 a creature has been a tuple, `(x, depth, speed)`, and the code that works on it has lived off by itself in separate functions: `distance_to_creature`, `update_creatures`, `draw_creatures`. Every one of those functions had to know how a creature is laid out and take the creature in as an argument. That style is called **procedural** programming. The data is in one place and the code is in another.

In this checkpoint they move together. A **class** describes a kind of thing, and an **object** is one of them. A `Creature` object holds its own `x`, `depth`, `speed`, and species, and it has methods that work on those values: it can measure its distance to the sub, move itself, and draw itself. What used to be `distance_to_creature(sub, creature)` becomes `creature.distance_to(sub)`. This is **object-oriented** programming.

### Most of `Creature` is Checkpoint 7 moved into a class

You have already written almost everything the `Creature` class does. This checkpoint takes those Checkpoint 7 functions and moves them inside the class, so keep your Checkpoint 7 open beside this one. Here is where each piece goes:

| In Checkpoint 7 | In this checkpoint |
|---|---|
| A creature is a tuple, `(x, depth, speed)` | A creature is a `Creature` object, built by `__init__` |
| `x, depth, speed = creature` unpacks the tuple | Nothing to unpack. The values are already stored as `self.x`, `self.depth`, and `self.speed` |
| `distance_to_creature(sub, creature)` | The `distance_to(self, sub)` method |
| `update_creatures(creatures, seconds)` moves every creature in a list | The `update(self, seconds)` method moves one creature. The provided `Game` does the looping |
| `draw_creatures(screen, sub, creatures)` draws every creature in a list | The `draw(self, screen, sub)` method draws one creature. The provided `frame()` does the looping |
| `spawn_creatures(sub, count)` | The same function, with one line changed so it builds `Creature` objects instead of tuples |

The math inside each body does not change. Only two things do: the values come from `self` instead of from unpacking a tuple, and a method works on one creature, so the loop moves out of it. For most of the `Creature` class and for `spawn_creatures`, the job is to take your Checkpoint 7 body and adjust it. The genuinely new work is `__init__`, `__str__`, and the `Sonar` class.

### Reading a class: a small example

Here is a class that has nothing to do with the game, so you can see the pieces before you write your own:

```python
class Lamp:
    def __init__(self, watts):
        self.watts = watts
        self.is_on = False

    def switch(self):
        self.is_on = not self.is_on
```

And here is how it gets used:

```python
desk = Lamp(60)         # builds a lamp: runs __init__ with watts = 60
desk.switch()           # runs switch on the desk lamp
print(desk.is_on)       # True
reading = Lamp(15)      # a second lamp, completely separate from the first
print(reading.is_on)    # False
```

- `Lamp(60)` builds an object. Python runs `__init__` on the new object, and the `60` arrives as `watts`.
- `self` is the object the method is running on. In `desk.switch()`, `self` is `desk`. You never pass `self` yourself. Python fills it in.
- `self.watts = watts` stores a value **inside the object**. Writing `self.` in front is what makes it last after the method ends. A plain `watts` would disappear when `__init__` returned.
- Each object keeps its own copy of its attributes. Switching `desk` on does nothing to `reading`.

Your `Creature` is the same shape: `__init__` stores values on `self`, and the other methods read and change them.

Two things change in the game:

- **Every species has its own look.** Each creature knows its `kind`, the three-letter code from Checkpoint 9, and passes it to the engine when it draws. A Glass Jelly, a Lure Angler, and a Leviathan no longer look alike.
- **A quiet sub hears farther.** The sonar becomes a `Sonar` object that remembers how long the sub has been sitting still. Stop moving for a few seconds and the sonar's reach grows by up to 50 percent. A dim ring on the screen shows how far you can hear right now.

### Why these two classes?

Designing with classes starts with the question "what are the things in this program, what do they know, and what can they do?" A creature knows its position, speed, and species, and it can move, measure a distance, and draw itself. The sonar knows how long the sub has been still, and it can say how far it hears. Each of those is a good class because the data and the code that uses it belong together. The provided `Game` class in `main.py` is a third example. It holds everything the game remembers from frame to frame. You don't write it, but it is worth reading as a worked example of a class.

### A note about the last checkpoint's code

Checkpoint 7's tuple functions are gone from this file, because they are now `Creature` methods, and Checkpoint 9's `census` and `scan_creatures` have been rewritten to use `Creature` objects. That means your old versions of those two won't paste in. The carried-over reference versions at the bottom of `main.py` already work with your `Creature` class. The ideas are the ones you already wrote, and the new versions read `creature.kind` instead of looking inside a tuple. Everything from Checkpoint 8 and earlier still pastes in as before.

---

## What to do

Open `main.py`. Fill in the bodies of everything between `BEGIN YOUR CODE (Checkpoint 10)` and `END YOUR CODE`: the `Creature` class, the `Sonar` class, and `spawn_creatures`. The `class` and `def` lines and docstrings are already written. Don't change them, or the constants above them.

> `frame()` and the `Game` class are provided. Each frame, `frame()` moves your creatures with `creature.update`, draws them with `creature.draw`, updates your `Sonar`, and asks it how far it hears. You don't need to add any calls yourself.
>
> Below `frame()` are **carried over** sections with reference versions of Checkpoint 9's seven functions, then Checkpoints 8, 6, 5, 4, 3, and 2. If you did those checkpoints, paste your own versions in over the references, except `census` and `scan_creatures` as described above.

### The `Creature` class

#### 1. `__init__(self, x, depth, speed)`

Builds the creature. Store the three arguments as attributes `self.x`, `self.depth`, and `self.speed`. Then set a fourth attribute, `self.kind`, to the creature's species code. You already wrote the function that finds it, `species_for` from Checkpoint 9. Give it the depth and the speed, in that order, and it returns the code.

#### 2. `distance_to(self, sub)` - returns a float

The straight-line distance in meters from this creature to the sub, with depth counted. This is Checkpoint 7's `distance_to_creature`, written as a method: the creature is `self`, so its position is `self.x` and `self.depth`.

#### 3. `update(self, seconds)` - void

Moves the creature sideways: `x` changes by `speed` times `seconds`. Depth and speed stay the same. This is the body of one pass through Checkpoint 7's `update_creatures` loop, written for a single creature. This changes the creature itself, so there is nothing to return.

#### 4. `draw(self, screen, sub)` - void

Draws the creature, the way Checkpoint 7's `draw_creatures` drew one. Find its screen position with `engine.world_x_to_screen` and `engine.world_y_to_screen`. Each takes the `sub` and a world coordinate, and gives back a screen coordinate. Put the two results together as the `(x, y)` pair `pos`. It faces right (`1`) when its speed is `0` or more and left (`-1`) when its speed is negative. Then call `engine.draw_creature(screen, pos, facing, self.kind)`. The `kind` is what gives each species its own look.

#### 5. `__str__(self)` - returns a string

A short description like `"SQD at 200 m, 3.0 m/s"`: the kind, the depth rounded to a whole number, and the speed with one decimal. Python calls `__str__` whenever the object is turned into text, with `print(creature)` or `str(creature)`. The game uses it for a `TRACKING` line on the screen.

### The `Sonar` class

This is the new idea in this checkpoint, so here is how it works before the steps. The sonar hears farther when the sub has been sitting still for a while. To know that, it has to **remember** two things between frames: where the sub was last frame, and how many seconds in a row the sub has stayed put. A plain function forgets everything when it returns. An object keeps its memory in attributes, which is why this is a class.

Every frame the game calls the sonar's `update` once. Each call compares the sub's position now with the position remembered from the last call. If it barely moved, the stillness counter grows. If it moved, the counter goes back to zero. Then the current position is remembered for next time.

#### 6. `__init__(self, base_range_m)`

Stores the argument as `self.base_range_m` (how far the sonar reaches at full power). Then set `self.still_seconds` to `0.0` (how long the sub has been still) and `self.last_x` and `self.last_depth` to `None` (where the sub was at the last update, which doesn't exist yet).

#### 7. `update(self, sub, seconds)` - void

Called once a frame. If there is a last position and the sub has moved less than `STILL_MOVE_M` since then (straight-line, depth counted), add `seconds` to `still_seconds`. If it moved farther, set `still_seconds` back to `0.0`. Either way, remember the sub's current `x` and `depth` for next time. The very first call has no last position, so it adds nothing.

Here is what a run looks like, with the frames half a second apart:

| Call | Where the sub is | What `update` does | `still_seconds` after |
|---|---|---|---|
| 1st | `x` 0, depth 100 | No last position yet, so it adds nothing | `0.0` |
| 2nd | `x` 0, depth 100 | Has not moved, so it adds `0.5` | `0.5` |
| 3rd | `x` 0, depth 100 | Has not moved, so it adds `0.5` | `1.0` |
| 4th | `x` 5, depth 100 | Moved, so it resets | `0.0` |
| 5th | `x` 5, depth 100 | Has not moved since the 4th call, so it adds `0.5` | `0.5` |

On every call, the last thing it does is remember the current `x` and depth, so the next call has something to compare with.

#### 8. `range_m(self, power)` - returns a float

How far the sonar reaches right now, in meters. At full power (`100`) with no quiet time it is `base_range_m`, and it scales with the battery, so power `50` gives half as much. Sitting still adds a bonus on top: the reach grows evenly from +0% with no quiet time to `+QUIET_BONUS` at `QUIET_SECONDS`, then stops growing. It helps to work it in pieces: the range the battery allows, then how much of the full quiet time has passed (as a fraction that can't go past the whole), then the bonus that fraction earns, then the range with the bonus added.

With a base of `120` m, these are the answers you should get:

| `power` | `still_seconds` | `range_m` |
|---|---|---|
| `100` | `0` | `120` |
| `100` | `3` | `150` |
| `100` | `6` or more | `180` |
| `50` | `0` | `60` |
| `50` | `3` | `75` |

### The function

#### 9. `spawn_creatures(sub, count)` - returns a list

This is Checkpoint 7's `spawn_creatures` with one change: each new creature is a `Creature` object instead of a tuple. Everything else is the same. Copy your Checkpoint 7 version in and change the one line that built a tuple. If you did not write it in Checkpoint 7, the spec there describes the same function.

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
- In `range_m`, first work out how much of the full quiet time has passed, as a fraction, and make sure that fraction never goes above 1. Then use it to scale the bonus. The 120 m examples above are a good way to check your answer.
- A good order: `Creature.__init__` first, since everything else needs it, then `distance_to`, `update`, and `__str__`, then `spawn_creatures`, then `draw`, then `Sonar`. Run `python check.py` after each one.

## If you're stuck / joining late

The carried-over sections at the bottom of `main.py` already have working versions of Checkpoints 2 through 9, so you don't need those files. Do the `SETUP.md` setup if you haven't, then write the two classes and the function here.
