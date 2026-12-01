# Checkpoint 11 - Special Creatures

**Module 11: Inheritance**
**Concepts:** inheritance, superclass and subclass, `super()`, overriding methods, polymorphism, `isinstance`

---

> **This briefing looks long, and that is on purpose.** Most of it is explanation, worked examples, and numbers to check your answers against, so you are never guessing what a step means. The list of things you actually write is short: it is the numbered headings under "What to do". Skim those first, and come back to the explanations when you get stuck.

## The story so far

In the last checkpoint every creature was a `Creature`, and they all behaved alike: drift sideways, draw yourself, report a distance. In this checkpoint three species get behavior of their own without anyone rewriting what they share.

**Inheritance** lets a new class start from one that already exists. `Creature` is the **superclass**. A class built on it is a **subclass**, and it gets every attribute and method of its parent for free. Then it can add new ones, or **override** an old one by defining a method with the same name. Inside the override, `super()` reaches the parent's version, so the subclass can do what the parent does and then a little more.

Three subclasses join the game:

- **`Jellyfish`** (Glass Jelly). It drifts like any creature and also bobs up and down.
- **`Anglerfish`** (Lure Angler). It is drawn like any creature, plus a wide, faint glow around it that spreads farther when you come close.
- **`Leviathan`**. It drifts slowly until it sees your light, then it hunts you. Press **L** to turn the light off and it loses you.

### Same call, different behavior

The provided `Game` class keeps all the creatures in one list and calls `creature.update(seconds)` on each. It never checks what kind each one is. A `Jellyfish` runs its own `update`, a `Leviathan` runs its own, and a plain `Creature` runs yours from the last checkpoint. One call, a different result depending on the object. That is **polymorphism**.

The provided `frame()` also uses `isinstance(creature, Leviathan)`, which is `True` for a Leviathan and `False` for any other kind of creature, to find hunters and put a red warning on the edge of the screen.

### A note about the last checkpoint's code

Your `Creature` and `Sonar` classes now sit near the top of `main.py` in a **carried over** section, above this checkpoint's code. A subclass can only be written after the class it builds on exists. If you did Checkpoint 10, paste your own `Creature` and `Sonar` over the reference versions. `spawn_creatures` is in this checkpoint's section with a working version already in place, and you change one line of it. Everything from Checkpoint 9 and earlier is carried over at the bottom as before.

---

## What to do

Open `main.py`. Fill in the bodies of everything between `BEGIN YOUR CODE (Checkpoint 11)` and `END YOUR CODE`: three subclasses and one function. The `class` and `def` lines and docstrings are already written. Don't change them, or the constants above them.

> `frame()` and the `Game` class are provided. They draw your creatures, move them with `update`, and warn you when a Leviathan is hunting. You don't need to add any calls yourself.

### The `Jellyfish` class

#### 1. `__init__(self, x, depth, speed)`

A Jellyfish is built the same way as any creature, so start by calling the parent's `__init__` with `super()`. Then add two attributes of its own: `self.anchor_depth`, the depth it was built at (the middle of its bobbing), and `self.age`, the seconds since it was built, starting at `0.0`.

#### 2. `update(self, seconds)` - void

A jelly drifts sideways like any creature, and it also bobs up and down around the depth it was built at, like a cork on a slow wave. This method does both. The sideways part is the parent's job. The bobbing is the new part, so here is how it works before the steps.

**The idea.** To bob, the depth has to be a number that rises and falls smoothly as time passes. The sine function does exactly that. `math.sin` (from the `math` module, Chapter 5, and `math` is already imported at the top of `main.py`) takes a number and gives back a number between `-1` and `1`. Feed it a number that keeps growing and the answer swings smoothly:

| The number you give it | What `math.sin` gives back |
|---|---|
| `0` | `0` (the middle) |
| about `1.6` | `1` (the top of the swing) |
| about `3.1` | `0` (back to the middle) |
| about `4.7` | `-1` (the bottom of the swing) |
| about `6.3` | `0` (a full bob, and then it repeats) |

The jelly's `age` is a number that keeps growing, so `math.sin` of something based on the age rises and falls forever. Two constants tune it:

- `JELLY_BOB_RATE` controls how fast it bobs. Multiply the age by it before handing the age to `math.sin`.
- `JELLY_BOB_M` controls how far it bobs. Multiply what `math.sin` gives back by it, which turns the range `-1` to `1` into `-6` to `6` meters.

The result is the **offset**: how far above or below the anchor depth the jelly is right now.

**The steps.**

1. Move sideways by calling the parent's `update` with `super()`, passing `seconds`.
2. Add `seconds` to `self.age`. The age is how long the jelly has been alive.
3. Work out the offset: the sine of the age scaled by `JELLY_BOB_RATE`, scaled by `JELLY_BOB_M`.
4. Set `self.depth` to `self.anchor_depth` plus the offset.

Step 4 sets the depth from the anchor every time. It does not add to the current depth, because the anchor never moves and the offset already says where the jelly should be. A new jelly starts at its anchor depth, because the sine of `0` is `0`.

**Check your numbers.** A jelly built at depth `100.0`, updated once a second, should have these depths:

| Age (seconds) | Depth |
|---|---|
| `0` (just built) | `100.0` |
| `1` | about `105.6` |
| `2` | about `104.1` |
| `3` | about `97.3` |
| `4` | about `94.0` |

You can test it right in Python: `j = Jellyfish(0.0, 100.0, 0.5)`, then `j.update(1.0)`, then `print(j.depth)`. It should print about `105.6`.

### The `Anglerfish` class

#### 3. `draw(self, screen, sub)` - void

Draw the angler the way `Creature` does, then lay a glow over it. In order:

1. Call the parent's `draw` with `super()`, passing `screen` and `sub`. That draws the fish itself.
2. Find the fish's screen position, the same way `Creature.draw` does. That method is in the carried over section above, so you can look at how it builds `pos`.
3. Pick the radius. When the sub is within `LURE_NEAR_M` meters, use `LURE_RADIUS_NEAR`. Otherwise use `LURE_RADIUS`. The `distance_to` method comes from `Creature`, so `self.distance_to(sub)` already works.
4. Call `engine.draw_glow(screen, pos, radius, LURE_COLOR)`.

`LURE_COLOR` is very dim on purpose. The engine stacks six layers of whatever color you give it, so a brighter color would turn into a solid ball. A big radius with a dim color gives a wide, faint halo.

### The `Leviathan` class

#### 4. `__init__(self, x, depth, speed, prey)`

Call the parent's `__init__` with `x`, `depth`, and `speed`. Then add two attributes of its own: `self.prey`, the sub it hunts (the object passed in as `prey`), and `self.cruise_speed`, its normal speed. It needs to remember the cruise speed because hunting changes `self.speed`.

#### 5. `is_hunting(self)` - returns `True` or `False`

`True` when the Leviathan can see your light, and `False` otherwise. It needs both of these to be true: the prey's light is on (`prey.light_on`), and the prey is within `HUNT_SIGHT_M` meters. It measures the distance with the `distance_to` it inherited, passing the prey as the sub. A lit sub 100 m away gives `True`. The same sub with its light off gives `False`, and so does a lit sub 400 m away.

#### 6. `update(self, seconds)` - void

This is the Leviathan's whole personality. Either it chases the light, or it cruises. In order:

1. Ask whether it is hunting by calling `self.is_hunting()`.
2. **If it is hunting**, do two things:
   - Set `self.speed` toward the prey. If the prey is to its right (`self.prey.x` is bigger than `self.x`), the speed is `HUNT_SPEED`. Otherwise it is the negative of that.
   - Move `self.depth` toward the prey's depth. If the prey is deeper (a bigger depth number), add `HUNT_SINK` times `seconds` to `self.depth`. If the prey is shallower, subtract it. If the depths are equal, leave it alone.
3. **If it is not hunting**, set `self.speed` back to `self.cruise_speed`. This is why `__init__` saved the cruise speed: hunting overwrites `self.speed`, so the Leviathan needs somewhere to remember its normal speed for when it loses your light.
4. Either way, finish by moving sideways with the parent's `update` (`super()` again, passing `seconds`).

**Check your numbers.** A Leviathan at `x` `0.0`, depth `1300.0`, cruise speed `0.5`, hunting a sub at `x` `100.0`, depth `1250.0` with its light on. After `update(1.0)`: the speed is `9.0`, the depth is `1295.0` (5 m closer to 1250), and `x` is `9.0`. Turn the light off and call `update(1.0)` again: the speed is back to `0.5`.

The Leviathan needs no `distance_to`, no `draw`, and no `__str__` of its own. It inherits all three from `Creature`, and the `TRACKING` line on screen uses the inherited `__str__`.

### The wiring

#### 7. `make_creature(x, depth, speed, sub)` - returns a creature

Builds one creature and returns it, using the right class for its species. In order:

1. Find the species code with `species_for`, as `Creature.__init__` does.
2. A `"JLY"` becomes a `Jellyfish` and an `"ANG"` becomes an `Anglerfish`. Both are built with `x`, `depth`, and `speed`, exactly like a plain `Creature`.
3. A `"LEV"` becomes a `Leviathan`. It takes one more argument, the sub it hunts, which is the `sub` this function was given.
4. Every other species is a plain `Creature`.

The version given to you returns a plain `Creature` every time, so the game looks the same until you write this.

#### 8. `spawn_creatures(sub, count)` - change one line

This is the last checkpoint's function, given to you again. Where each new creature is built, call `make_creature` instead of building a plain `Creature`. That is the only change.

---

## Try it

Run `python main.py`. Dive and look around.

- **Shallow water.** The Glass Jellies bob gently while they drift.
- **Around 300 to 700 m.** Lure Anglers wear a faint amber halo, and it spreads wider when you get close.
- **Below 1200 m.** Leviathans live here, and the hull takes damage this deep, so you only have a short visit. A heavy ballast, such as 100 kg, gets you there fast. When a Leviathan sees your light it swims straight at you, the edges of the screen go red, and you hear from something on the radio. Press **L** to turn your light off and it loses you. The `TRACKING` line and your sonar still show where it is in the dark.

---

## Done when

`python check.py` prints **20 / 20** (100 points). It checks:

- `Jellyfish` is a subclass of `Creature`, keeps the attributes `Creature` sets, adds `anchor_depth` and `age`, still drifts sideways, and bobs around its starting depth by no more than `JELLY_BOB_M`
- `Anglerfish` is still drawn as a creature, and adds a glow of the right size, wider when the sub is within `LURE_NEAR_M`
- `Leviathan` stores its `prey` and `cruise_speed`, inherits `distance_to` and `__str__`, hunts only a lit sub within `HUNT_SIGHT_M`, swims toward the sub on either side and closes the depth gap, and goes back to its cruise speed when it loses the light
- `make_creature` builds the right class for each species and a plain `Creature` for the rest
- `spawn_creatures` still behaves as before, and builds its creatures through `make_creature`
- one loop can update, draw, and print a mixed list of creature kinds

Submit `main.py` to Canvas. `check.py` runs the same checks the grader uses.

---

## Hints

- A subclass is written `class Jellyfish(Creature):`. The name in parentheses is the parent. Everything the parent has, the subclass has too, unless it defines its own method with the same name.
- `super()` means "the parent class." Calling `super().__init__(...)` with the arguments `Creature.__init__` expects runs the parent's `__init__` on this same object, which sets `self.x`, `self.depth`, `self.speed`, and `self.kind` for you. You don't pass `self`. Write the new attributes after that call.
- A subclass `__init__` can take more parameters than its parent. `Leviathan.__init__` takes `prey`. Pass the parent only the arguments the parent expects.
- Overriding does not erase the parent's method. `super().update(seconds)` inside your `update` runs the parent's version first, and then your code adds to it.
- Because `Jellyfish` and `Leviathan` are `Creature` objects too, `isinstance(jelly, Creature)` is `True` and a list can hold all of them.
- `sub.light_on` is `True` or `False`. A condition that joins two tests with `and` works for `is_hunting`.
- Hunting has two parts, the speed (sideways) and the depth. Compare `self.prey.x` with `self.x` for the first, and `self.prey.depth` with `self.depth` for the second.
- For `make_creature`, the same kind of `if`/`elif` ladder you used for grades and alerts works. Check `species_for(depth, speed)` and build a different class in each branch.
- Test as you go. Python can build one directly: `Jellyfish(0.0, 100.0, 0.5)` and `print(j.depth)` after `j.update(1.0)`. Run `python check.py` after each class.
- A good order: `Jellyfish`, then `Anglerfish`, then `Leviathan`, then `make_creature`, then the one line in `spawn_creatures`.

## If you're stuck / joining late

The carried-over sections of `main.py` already have working versions of Checkpoints 2 through 10, so you don't need those files. Do the `SETUP.md` setup if you haven't, then write the three subclasses and `make_creature` here.
