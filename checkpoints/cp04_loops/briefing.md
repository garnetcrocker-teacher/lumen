# Checkpoint 4: Launch Countdown, Depth Gauge, and Sonar

**Module 4: Repetition Structures**
**Concepts:** `while` loops, `for` loops with `range()`, input validation loops, an `if`/`else` inside a loop, augmented assignment (`-=`, `+=`)

---

## The story so far

Checkpoints 2 and 3 are carried into this checkpoint's `main.py`: the pre-dive
intake at the very bottom, and your five Checkpoint 3 functions just above it.

This checkpoint adds three new things, and each one is built with a loop:

- A **countdown** that counts down out loud and beeps before the window opens.
- A **depth gauge** down the right edge of the screen, color-coded by how
  dangerous each depth is. It reuses the `hull_status` function from the last
  checkpoint.
- A long-range **sonar sweep**: a few pulses that slowly and continuously travel
  outward from the sub, much farther than your light reaches. It gives you some
  awareness of what is out there before you are close enough to see it.

---

## What to do

Open `main.py`. Fill in the four functions between `BEGIN YOUR CODE
(Checkpoint 4)` and `END YOUR CODE`. Do not change the `def` lines.

> Below your code, `frame()` is provided (nothing to change there). After it comes
> a **Checkpoint 3 (carried over)** section with working reference versions of
> all five of the last checkpoint's functions, then a **Checkpoint 2 (carried
> over)** section with the pre-dive intake. If you did those checkpoints, paste
> your own versions in over the references. There is one small wiring change
> either way: the pre-dive intake's target-depth line now calls this
> checkpoint's `read_valid_depth()` instead of a plain `int(input())`, and right
> before launch it now calls your new `countdown_to_dive()`.

### 1. `read_valid_depth()`: a validation `while` loop

- Ask `Target depth (m): ` and read a whole number (`int(input(...))`).
- If it is `< 1` or `> 6000`, print `Out of range. Enter 1 to 6000.` and ask
  again.
- Loop until the number is in range, then `return` it as an `int`.
- Assume the pilot types digits. (We will deal with bad text like `"abc"` later.)

### 2. `countdown_to_dive(seconds)`: a `while` loop with a decision inside it

A real launch sequence, not just a delay. From `seconds` down to `1`, once per
number:

| Step | What to do |
|---|---|
| 1 | `print(f"T-minus {seconds}...")` |
| 2 | play a beep: normally `engine.play_tone(BEEP_FREQ, BEEP_MS)`, but once `seconds` is `URGENT_THRESHOLD` or less, play the higher-pitched `engine.play_tone(URGENT_FREQ, BEEP_MS)` instead |
| 3 | `engine.wait(1)` to pause one second |
| 4 | subtract `1` from `seconds` |

Once the count reaches `0`, `print("DIVE.")` and play the longer launch tone,
`engine.play_tone(DIVE_FREQ, DIVE_MS)`.

`BEEP_FREQ`, `BEEP_MS`, `URGENT_THRESHOLD`, `URGENT_FREQ`, `DIVE_FREQ`, and
`DIVE_MS` are already defined at the top of the file.

| Call | Prints | Beeps at |
|---|---|---|
| `countdown_to_dive(5)` | `T-minus 5...` through `T-minus 1...`, then `DIVE.` | normal, normal, urgent, urgent, urgent, then the dive tone |
| `countdown_to_dive(2)` | `T-minus 2...` `T-minus 1...` `DIVE.` | urgent, urgent, then the dive tone |

### 3. `draw_depth_ticks(screen, sub)`: a `for` loop, colored by a decision

Loop over `range(0, TICK_MAX + 1, TICK_STEP)` so that `d` takes on `0, 100, 200,
... 2000`. (The `+ 1` is what makes `2000` itself get included, because the stop
value of `range` is normally left out.) For each depth `d`:

| Step | What to do |
|---|---|
| 1 | `status = hull_status(d, sub.rated_depth)` (your Checkpoint 3 function) |
| 2 | pick a color: `"OK"` gives `OK_COLOR`, `"CAUTION"` gives `CAUTION_COLOR`, anything else gives `BREACH_COLOR` |
| 3 | `y = engine.world_y_to_screen(sub, d)` converts meters to a screen position |
| 4 | `engine.draw_tick(screen, y, d, color)` draws the line and its label |

`OK_COLOR`, `CAUTION_COLOR`, and `BREACH_COLOR` are already defined for you at
the top of the file. They are the same colors the `HULL:` readout uses.

### 4. `draw_sonar_rings(screen, sub)`: a `for` loop, animated over time

Sonar reaches much farther than your light (`SONAR_RANGE_MAX = 480` pixels,
versus `155` for the light). Instead of sitting still, a few pulses are always
slowly traveling outward, then resetting back to the sub and starting over, like
a real sonar ping. The range still depends on battery, the same way the light
does: `0` pixels at a dead battery and `SONAR_RANGE_MAX` at a full one.

Think of `engine.now()` as a stopwatch that starts at `0` when the game opens
and never stops climbing. Turning that number into a pulse's radius takes a few
steps:

1. **Find how far into the sweep the game is.** `engine.now() / SWEEP_SECONDS`
   only ever grows, from `0` upward forever. Each whole number is one full ping
   finished.
2. **Turn that endless growth into a repeating `0` to `1` cycle.** Taking the
   value from step 1 modulo `1` (`% 1.0`) throws away the whole number part and
   keeps only what is left over. For example, `2.3 % 1.0` is `0.3`. That is the
   trick that makes a pulse restart at the sub every `SWEEP_SECONDS` instead of
   flying off the edge of the screen forever.
3. **Stagger the pulses** so that each one has its own starting point in the
   cycle and they do not stack on top of each other. Loop over
   `range(PULSE_COUNT)`. For pulse `i`, add `i / PULSE_COUNT` (`0, 0.25, 0.5,
   0.75` for 4 pulses) before taking `% 1.0`. Now each pulse has its own
   number for how far along it is.
4. **Turn that `0` to `1` fraction into a pixel radius** by multiplying it by
   `SONAR_RANGE_MAX`. This is the pulse's true position.
5. **Only show the pulse if your battery can detect it.** Draw the pulse only if
   that radius is within this frame's battery-scaled `sonar_range`
   (`sub.power * (SONAR_RANGE_MAX / 100)`). Past that point the ping is still out
   there, but your equipment cannot pick it up.
6. **Draw the pulse** centered on the sub with
   `engine.draw_ring(screen, (engine.WIDTH // 2, engine.SUB_SCREEN_Y), radius)`.

Worked example with a full battery (`sonar_range` equals `SONAR_RANGE_MAX`, so
every pulse is always visible): at `t = 0` the four pulses sit at radius `0,
120, 240, 360`. By `t = 8.0` (half a sweep) they have moved to `240, 360, 0,
120`, because the third and fourth have already wrapped back around.

At a lower battery, `sonar_range` shrinks below `SONAR_RANGE_MAX`, so some
pulses will be traveling past what you can currently detect. Step 5 makes
those pulses simply not get drawn that frame, instead of bunching up at a
shrunken edge. Expect anywhere from `0` to `PULSE_COUNT` pulses to be visible at
once, depending on where each one is in its trip.

---

## Try it

Run `python main.py`. The pre-dive intake now rejects an out-of-range target
depth. Try `-5`, then `99999`, then `1200`. After you enter your dive plan, the
terminal should count down out loud, `T-minus 5...` through `T-minus 1...`,
beeping each second (higher-pitched for the last 3), then print `DIVE.` before
the window opens.

Once you are in, four sonar pulses should be slowly and smoothly expanding
outward from the sub. Each one resets to the center every several seconds, and
they reach much farther than your light's cone. The depth scale on the right
should show green ticks near the surface, turning yellow past 1000 m and red
past 1500 m (assuming a 1000 m rated hull).

Leave the light on for a while and watch `PWR` drain. As it drops, the sonar
pulses should start disappearing before they reach the edge of the screen,
instead of shrinking in toward the sub. They are still moving at the same speed.
Your instrument just cannot detect them that far out anymore. Finally, confirm
you cannot descend once `PWR`, ballast, or `HULL` hits 0. That is the same gate
as the last checkpoint, now with hull added.

---

## Done when

`python check.py` prints **20 / 20** (100 points). It checks:

- `read_valid_depth()` rejects out-of-range numbers and returns the first
  valid one, as an `int` (the boundaries `1` and `6000` are included)
- `countdown_to_dive()` prints the right `T-minus` and `DIVE.` lines, beeps at
  the right pitch at each step, and pauses once per second
- `draw_depth_ticks()` calls `engine.draw_tick` once per marker (`0` to
  `2000`), with the correct on-screen position **and** the correct color for
  each depth
- `draw_sonar_rings()` calls `engine.draw_ring` with the right radius for
  each *currently visible* pulse (some may be out of range and correctly not
  drawn), at several different combinations of battery level and time,
  always centered on the sub

Submit your `main.py` to Canvas. Run `check.py` first to see your score. The
grader runs the same check on the file you turn in.

---

## Hints

- The validation loop has this shape: read the value once before the loop, then
  `while value < 1 or value > 6000:` and ask again inside it.
- In `countdown_to_dive`, the `if`/`else` that picks the beep goes *inside* the
  `while` and is checked fresh on each pass, because `seconds` is a different
  number every time around.
- In `range(0, TICK_MAX + 1, TICK_STEP)`, the `+ 1` is what makes `2000`
  itself get drawn.
- `draw_depth_ticks` needs an `if`/`elif`/`else` *inside* the `for` loop, with
  one decision per depth.
- In `draw_sonar_rings`, `sonar_range` only depends on `sub.power`, so compute it
  once before the loop instead of once per pulse. Only each pulse's own
  fraction changes.
- If your pulses never seem to reset, check that you are taking `% 1.0` of the
  whole `(engine.now() / SWEEP_SECONDS + offset)` expression, not just part of it.
- Multiply by `SONAR_RANGE_MAX` to get a pulse's radius, *not* by `sonar_range`.
  The `sonar_range` value only comes in for the visibility check (step 5).
  Mixing the two up makes pulses speed up and slow down as the battery drains,
  instead of just fading from view at a shorter distance.
- All of the drawing and countdown functions return nothing. They just loop
  (and print, or draw).

## If you are stuck or joining late

You do not need your Checkpoint 2 or 3 files. The carried-over sections at the
bottom of `main.py` already have working versions of both, already wired
together (battery through `clamp_battery()`, target depth through this
checkpoint's `read_valid_depth()`). Do the `SETUP.md` setup if you have not, then
fill in the four function bodies here. If you *did* do Checkpoints 2 and 3, swap
your own code into those sections so the game stays fully yours.
