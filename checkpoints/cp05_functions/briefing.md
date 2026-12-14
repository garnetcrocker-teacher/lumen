# Checkpoint 5: Breaking frame() Apart

**Module 5: Functions**
**Concepts:** defining and calling functions, void functions, parameters, calling a function from inside another function

---

## The story so far

The `frame()` function has two main jobs: draw the dashboard and read the
keyboard. Until now, both jobs sat inline, mixed together in one function. In
this checkpoint you pull each job out into its own function. For that part,
almost nothing you write changes how the game looks when it runs. If you do it
right, the depth gauge, sonar, and HUD should look and play just like they did
in Checkpoint 4, only organized better.

There is also something new: you can now drift sideways with `A` and `D`. The
sub stays centered on the screen either way. The water and the drifting specks
scroll past it instead, the same way the world already scrolls vertically as you
dive. There is no limit to how far you can go in either direction, and the game
now keeps an odometer of how far you have drifted in total, in both directions.
It is on the dashboard, bottom right.

There is also a reason to drift now, not just the ability to. A circular
recharge base sits somewhere out there (`sub.base_x` and `sub.base_depth` mark
its center, and `sub.base_radius` is its size). You do not need to land on an
exact point. Just get inside the circle, and your oxygen and power refill
instead of draining. Your `POSITION` reading (top-left, under `DEPTH`) tells you
where you are. You will build the piece that tells you how far the base's edge
still is, so you know when you have made it.

Most of `draw_dashboard` and `handle_controls` should go quickly, because you are
not writing new logic for them. Nearly every line you need is already sitting,
almost word for word, in the `frame()` function of your own Checkpoint 4
`main.py`. Open it side by side with this one. The sideways movement flags, the
odometer readout, and the base distance readout are the new pieces. The two new
readouts need two new functions, `format_distance` and `distance_to_base`, to
decide how to show them.

---

## What to do

Open `main.py`. Write FOUR functions between `BEGIN YOUR CODE (Checkpoint 5)`
and `END YOUR CODE`. Unlike every checkpoint before this one, there is no `def`
line waiting for you. You decide the name and parameters yourself and write the
whole function.

> Below your code, `frame()` is provided, and it is now much shorter. After it
> comes a **Checkpoint 4 (carried over)** section with reference versions of the
> last checkpoint's four functions, then **Checkpoint 3 (carried over)** with
> reference versions of all five of that checkpoint's functions (your functions
> in this checkpoint call several of those directly), then **Checkpoint 2
> (carried over)** with the pre-dive intake. If you did those checkpoints, paste
> your own versions in over the references.

### 1. `format_distance(meters)`: returns a string

Write a function that turns a number of meters into a display string:

- below 1000, show it in meters with no decimal place: `"340 m"`
- 1000 or above, show it in kilometers with one decimal place: `"1.2 km"`

There is nothing to copy for this one in your old checkpoints. The logic is new,
but its shape (an `if`/`else` that picks one of two return values) is the same
idea as `hull_status` or `oxygen_state` from Checkpoint 3. Unlike those two
functions, this one hands back a string that is a measurement, not a status word.

### 2. `distance_to_base(sub)`: returns a string

The recharge base is a circle, not a single point, so "distance to it" really
means "distance to its edge". Once you are inside, that distance is 0.
`sub.base_x` and `sub.base_depth` mark the circle's center, and `sub.base_radius`
is its size, all in the same real meters as `sub.x` and `sub.depth`.

Find the straight-line distance from the sub to the base's center using the
Pythagorean theorem. The sideways gap and the depth gap are the two legs of a
right triangle, and the straight-line distance is the hypotenuse. Subtract
`sub.base_radius` from that to get how far outside the *edge* you are. The
result is 0 or negative once you are inside. Then:

- if it is 0 or negative (inside), return `"IN RANGE"`
- otherwise, return `format_distance()` of that edge distance

There is nothing to copy here either. It is new, the same as `format_distance`.
Notice that this function calls that one.

### 3. `draw_dashboard(screen, sub, alert)`: void

This function does everything that Checkpoint 4's `frame()` did with
`draw_hull_status` and `draw_hud_text`: the hull line, the O2 line, the STATUS
line (including the `if`/`elif`/`else` that picks its color), and the controls
hint line at the bottom. `frame()` hands you `alert` already worked out, the
same as before. Copy those lines in, decide what the function needs as
parameters to run them, and write the `def` line.

The controls hint text needs one update, since it now has to mention the new
keys. It should read exactly:

```
S dive   W rise   A/D drift   F light   ESC quit
```

Then add two more lines, using the functions you just wrote.

Call `format_distance(sub.total_drift)` and draw the result as
`"DRIFTED: " + format_distance(sub.total_drift)` in the bottom-right corner,
which mirrors the hint line's spot in the bottom-left. Use the same size (13)
and color (`(120, 140, 155)`) as the hint line, the position
`(engine.WIDTH - 16, engine.HEIGHT - 26)`, and the anchor `"topright"`. The engine
keeps `sub.total_drift`, a running total in meters of how far you have drifted
sideways, counting both directions.

Call `distance_to_base(sub)` and draw the result as
`"BASE: " + distance_to_base(sub)`, at `(engine.WIDTH // 2, 86)`, with the anchor
`"midtop"` and the same size and color as the other two.

### 4. `handle_controls(sub)`: void

This function does everything that Checkpoint 4's `frame()` did with the `S`,
`W`, and `F` keys. Use the same three `if` statements, including the same
`can_descend(...)` gate on `S`, and copy them in as they were.

Then add two more `if` statements that match the exact shape of the `S` and `W`
ones. There is nothing to copy for these, since they are new in this
checkpoint:

| Condition | Effect |
|---|---|
| `A` held | `sub.moving_left = True` |
| `D` held | `sub.moving_right = True` |

That is all. You are just setting a flag, the same as `sub.descending` or
`sub.ascending`. The engine applies the actual sideways movement every frame and
resets both flags afterward, exactly like it already does for diving and rising.

`draw_dashboard` and `handle_controls` change things (they draw to the screen or
change `sub`) and hand nothing back. That is what makes them void instead of
value-returning. `format_distance` and `distance_to_base` are the opposite.
Neither one draws or changes anything. They just hand a string back to whoever
called them. Inside `draw_dashboard`, you call both of them, so one of your own
functions is calling another, along with `hull_status`, `oxygen_state`, and
`can_descend` from Checkpoint 3. And `distance_to_base` itself calls
`format_distance`. A void function can use another function's return value. It
just does not pass anything back to *its own* caller.

---

## Try it

Because nothing is pre-written in this checkpoint, running `python main.py`
before all four functions exist will crash with a `NameError`. That is expected,
not a bug. Get them written, then run it. The countdown, the depth gauge, the
sonar sweep, and the HULL, O2, and STATUS readouts should all behave exactly like
Checkpoint 4. If something there looks different, compare against what
Checkpoint 4's `frame()` did, line by line. You probably dropped or changed
something in the copy.

Then try `A` and `D`. The sub stays put in the middle of the screen, and the
drifting specks in the water should visibly slide the other way, the same idea
as watching the water shift as you dive, just sideways. There is no wall. Hold one
direction long enough and you will keep going. Watch the bottom-right corner: the
DRIFTED readout should climb the whole time, and switch from meters to
kilometers once it passes 1000.

Watch the BASE readout too. It should shrink as you approach (diving and rising
count as well as drifting, since the base has a depth too), then switch to
`IN RANGE` once you are inside. Once it does, watch O2 and PWR (top-left) climb
instead of drain for as long as you sit there.

---

## Done when

`python check.py` prints **21 / 21** (100 points). It checks:

- `format_distance()` formats both a value under 1000 and a value over 1000
  correctly
- `distance_to_base()` computes the real straight-line distance to the base
  correctly (it is checked with a sub positioned off-axis in both `x` and
  `depth` at once, so an implementation that only checks one axis will not
  pass), returns `"IN RANGE"` once inside, and uses `format_distance()`
  correctly for the size otherwise
- `handle_controls()` sets `sub.descending`, `sub.ascending`,
  `sub.moving_left`, `sub.moving_right`, and `sub.light_on` correctly for
  different key combinations, including that `S` is correctly blocked when
  `can_descend` is `False`
- `draw_dashboard()` draws exactly the right five lines of text plus the hull
  status, with the right position, size, and color on each, checked across all
  three alert levels, so the color logic has to be complete

Submit your `main.py` to Canvas. Run `check.py` first to see your score. The
grader runs the same check on the file you turn in.

---

## Hints

- Copy the lines from your own Checkpoint 4 `frame()` first, then figure out the
  `def` line. Do not try to write `draw_dashboard` or `handle_controls` from
  memory. `format_distance` and `distance_to_base` are the two functions here with
  no source to copy from.
- A function's parameters are whatever the lines inside it need from outside. If
  a line uses `screen`, `sub`, or `alert`, that is a parameter. `distance_to_base`
  needs `sub`, since it reads `sub.x`, `sub.depth`, `sub.base_x`,
  `sub.base_depth`, and `sub.base_radius`. That is five different values off the
  same object, which is exactly when passing in the whole `sub` makes more sense
  than five separate parameters.
- Python's `**` operator handles both squaring and square roots (`x ** 0.5` is a
  square root), so you do not need to `import math` unless you would rather use
  `math.sqrt()`.
- `handle_controls` does not need `elif`. Each key is its own independent `if`,
  exactly like before. `A` and `D` are two more independent `if`s in the same
  style, not a special case.
- If `check.py` says `draw_dashboard` drew the wrong number of lines, count your
  `draw_hud_text` calls against the six things it is supposed to draw (hull
  status, O2, STATUS, the hint line, DRIFTED, and BASE).

## If you are stuck or joining late

You do not need your Checkpoint 2, 3, or 4 files. The carried-over sections at
the bottom of `main.py` already have working versions of all three. Do the
`SETUP.md` setup if you have not, then write the four functions here, copying
from the reference `frame()`-style logic in those carried-over sections the same
way you would from your own Checkpoint 4 file. If you *did* do the earlier
checkpoints, swap your own code into those sections so the game stays fully yours.
