# LUMEN - instructor guide

A semester-long Pygame project for Intro to Python (Gaddis, *Starting Out with
Python*). Students build one game across ten checkpoints (cp02 to cp11), one per module, plus a
midterm project and a final project.

**Carry-forward model.** From cp03 on, each checkpoint's `main.py` contains a
marked section for every earlier checkpoint plus the new week's blanks. Earlier
sections ship pre-filled with a reference solution, so:

- a student who did the earlier weeks pastes their own code in over the reference
  (the point: by December the file is theirs, built piece by piece);
- a student joining late still gets a runnable game and only has to do the
  current section.

`check.py` grades **only the current week's** work, so it doesn't matter whose
version of the earlier code is in the file. Downside: every later checkpoint's
`main.py` contains the earlier reference solutions - fine, since those weeks are
already due, but don't post checkpoints ahead of schedule.

---

## Repo layout

```
lumen/
  engine.py              canonical shared engine - the ONLY copy you edit
  radio.py               canonical radio (cp08 on) - edit here; sync_engine.py copies it
  requirements.txt       pygame-ce, pinned
  SETUP.md               student venv instructions (Windows / Mac / Linux)
  student_handout.md     one-page "how checkpoints work" - hand out week 1
  INSTRUCTOR.md          this file
  checkpoints/
    cp02_io/             main.py + briefing.md + check.py + engine.py (copy)
    cp03_decisions/
    ...                  cp04 ... cp11_inheritance
    midterm_project/     the project after cp07 (main, briefing, crash check, engine)
    final_project/       the project after cp11 (main, briefing, crash check, engine, radio)
  solution/              reference answers - DO NOT distribute
  tools/
    sync_engine.py       copies engine.py into every checkpoint folder
```

### Editing the engine

Edit **only** `lumen/engine.py`, then run:

```
python tools/sync_engine.py
```

That copies it into every `checkpoints/cpNN/` folder (each ships as a
self-contained zip, so each needs its own copy). Bump `ENGINE_VERSION` in
`engine.py` when you make a change students must pick up, and tell them in the
Canvas announcement: "replace your engine.py; it should say ENGINE_VERSION 1.3".

---

## Distributing to students

Per checkpoint: zip the `checkpoints/cpNN_name/` folder and attach it to a Canvas
assignment, released on the module schedule below. Do **not** post the whole repo
or the Git URL - from cp03 on, each checkpoint's `main.py` contains a working
reference solution to the *immediately preceding* checkpoint (the carry-forward
model - see "Carry-forward model" above).

An optional read-only public GitHub mirror containing only the *current*
checkpoint is fine for students who ask.

### There is no clean fix for the early-answer-key exposure, and that's fine

Publishing checkpoint N necessarily hands out a working answer to checkpoint
N-1. A Canvas `unlock_at` on the assignment plus a lock on its Files folder
looks like a fix, but it isn't one once late submission is allowed: a student
still legitimately working on N-1 after the class has moved on is, by design,
exactly the student who should *not* yet see N-1's answer sitting in N's
`main.py` - and locking N to N-1's due date does nothing for them, while
locking it any looser protects no one. There's no timestamp that satisfies
"available to everyone who needs to keep moving" and "invisible to anyone still
working on the previous week" at once.

Given that, don't try to engineer around it - manage it instead:

- **Publish each checkpoint only when you're actually ready for students to see
  it**, not automatically on a schedule. The gate is you deciding to ask for the
  upload, not a Canvas date.
- **Grade from the submitted `main.py`, not a self-reported score** (already the
  model - see Grading below), and skim submissions for a suspiciously-perfect,
  suspiciously-early Checkpoint 2 that looks copied from a Checkpoint 3 packet.
- **Lean on the proctored module tests** for the individual-accountability
  backstop that self-paced, late-submission-friendly checkpoints can't provide
  on their own.

---

## Grading

Every checkpoint has `check.py`. It runs offline, opens no window, prints
`[PASS]`/`[FAIL]` per requirement and a line like:

```
SCORE: 16 / 16      POINTS: 100 / 100
```

**Students submit their `main.py`** - the file they edited - to the Canvas
assignment. Not the check.py output (trivially forgeable) and not check.py itself
(identical for everyone). `check.py` is the student's own pre-flight check; you
run the same `check.py` on the `main.py` they turned in to produce the grade.

To grade one submission by hand: drop it into a clean copy of the checkpoint
folder as `main.py` and run `python check.py`.

To grade a whole folder at once: `python tools/grade.py <checkpoint_folder_name>
<submissions_folder>` (student work is now anonymized first: use `Grading Pipeline\scripts\score_lumen.py <checkpoint number>`, which calls this tool on `Grading Pipeline\Python Programming I\anonymized\cpNN`).
It runs every `.py` file in that folder (any name except `main.py`/`check.py`/
`engine.py`) through a fresh copy of that checkpoint's canonical `check.py` +
`engine.py` in an isolated temp dir - never the possibly-stale copies sitting in
the submissions folder itself, and never touching one student's file while
grading another's. A 15-second timeout guards against a hung/looping submission
blocking the batch. Writes `grades.csv` (student, file, status, score, points) and
`logs/<name>.txt` (that student's full `[PASS]`/`[FAIL]` output) into the
submissions folder - both already covered by the `Student_*` `.gitignore` entries.

Canvas assignment is 100 points; `check.py` already normalizes to 100. Suggested
weight: each checkpoint small; the payoff is the finished game and the Module 12
/ Final capstone.

`check.py` can still be gamed by hard-coding returns to match the visible test
cases. Skim each `main.py` (you're collecting them anyway) and lean on the
proctored module tests for individual accountability. Later checkpoints' `check.py`
use less predictable inputs to raise the effort of faking it.

---

## Semester map

Class dates are taken straight from the calendar you supplied. "Due" dates are
suggestions - about a week after the module block closes, kept clear of the
proctored module tests.

| Checkpoint | Class dates | Module | Students write (concept) | check.py verifies |
|---|---|---|---|---|
| **cp02_io** | Sep 1, 8 | 2 - Input/Processing/Output | Terminal pre-dive intake: `input()`, `int()`/`float()`, arithmetic, formatted `print()` | dive plan saved with correct types; briefing printed |
| **cp03_decisions** | Sep 10, 15 | 3 - Decisions & Boolean Logic | Bodies of `clamp_battery()` (if), `hull_status()`, `oxygen_state()` (if/elif/else), `can_descend()` (3-arg `and` chain), `overall_alert()` (elif + `or`, order-sensitive) | 28 known input/output cases, boundary- and ordering-focused |
| **cp04_loops** | Sep 17, 22 | 4 - Repetition | `while` input-validation (`read_valid_depth`) and a `while` launch countdown with an `if`/`else` inside it (`countdown_to_dive`, beeps via new `engine.play_tone`/`engine.wait`); `for` loop over `range()` coloring the depth gauge by a decision reused from cp03's `hull_status`; `for` loop over `PULSE_COUNT` animating an outward-sweeping, battery-scaled sonar ping via `engine.now()` and `%` wraparound | boundary-focused value checks; countdown text/beep-order/wait-count checks; tick position + color; sonar radius at controlled `(power, t)` combinations |
| **cp05_functions** | Sep 24, 29, Oct 1 | 5 - Functions | `frame()`'s two real jobs (drawing the dashboard, reading the keyboard) split into two void functions students name and write entirely themselves - no `def` line given, unlike every other checkpoint. `handle_controls()` also gains unbounded sideways movement (`A`/`D` -> `sub.moving_left`/`sub.moving_right`, two more flags in the exact shape of the existing ones) - genuinely new, not copyable from cp04. Two more functions are value-returning: `format_distance(meters)` turns the engine's new `sub.total_drift` odometer into "340 m"/"1.2 km", and `distance_to_base(sub)` computes the real straight-line distance to the edge of a circular recharge base itself (`dx`/`dy`/sqrt/subtract radius - depth counts, not just sideways position; the base refills O2/power instead of draining them while the sub sits inside it) and turns that into "340 m"/"IN RANGE" by calling `format_distance` internally - both called from inside `draw_dashboard()`, so students see a void function calling value-returning ones of their own, one of which calls another | key-handling side effects incl. the `can_descend` gate and the new drift flags; exact draw calls (text/position/size/color) with no extras or omissions, checked across all three alert levels; `format_distance()`'s and `distance_to_base()`'s formatting branches each checked directly |
| **cp06_files** | Oct 6, 8 | 6 - Files & Exceptions | Back to Module-4-style `def` line + docstring + placeholder body (`pass`/`return 0, 0.0, 0.0, 0.0`) - cp05's bare-comment "write your own def line" was specific to a module about defining functions, not a new permanent style. Three functions: `save_dive_log(pilot, depth, alive, path)` appends one CSV row per dive (`pilot,depth,outcome`) to `dive_log.csv`, writing a header first if the file doesn't exist yet (`os.path.exists`, not an exception - append mode never raises `FileNotFoundError`); `load_dive_stats(path)` reads that same log back and returns `(count, average, minimum, maximum)` as a 4-tuple, wrapping the read in `try`/`except FileNotFoundError` for a fresh install and each row's depth conversion in its own `try`/`except ValueError` to skip a corrupted line instead of crashing; `save_best_dive(pilot, depth, alive, path)` reads a *second* file, `best_dive.txt`, wrapping that read in `try`/`except FileNotFoundError` too, and only overwrites it - in write mode (`"w"`) - when this dive is both `alive` and deeper than whatever depth it just read back out. Most dives leave the file untouched, so this is a read-compare-then-maybe-write, a genuinely different shape from `save_dive_log`'s unconditional append. All three are called from provided (not student-written) intake/post-dive wiring; `engine.run()` returns the final `sub` so `main.py` can log how the dive ended | header written exactly once, never duplicated on later calls; correct `SURVIVED`/`LOST` outcome; `load_dive_stats()`'s count/average/min/max all checked against several out-of-order logged depths, not just the first or last row, plus `(0, 0.0, 0.0, 0.0)` on a missing file and a corrupted row skipped without crashing; `save_best_dive()` checked to set the record on the first survived dive, leave it alone against both a shallower survived dive and a deeper *unsurvived* one, and overwrite it only when a later dive is both alive and deeper |
| **cp07_lists** | Oct 15, 20, 22 | 7 - Lists & Tuples | `def` line + docstring + placeholder body again. Creatures are `(x, depth, speed)` tuples in one provided `creatures` list. Six functions: `spawn_creatures(sub, count)` builds a list with `append` and the `random` module; `distance_to_creature(sub, creature)` indexes or unpacks a tuple and redoes the Pythagorean distance, called from two other functions; `update_creatures(creatures, seconds)` loops by index and rebuilds each tuple in place, since tuples are immutable; `cull_creatures(sub, creatures)` filters into a new list (no remove-while-iterating); `sonar_contacts(sub, creatures)` filters by a power-scaled range, then sorts; `draw_creatures(screen, sub, creatures)` loops, unpacks, and finally uses `world_x_to_screen`, with `facing` from the sign of the speed. `frame()` is provided and runs update/cull/spawn around the sub, so the endless world keeps a small crowd near the player | 22 checks: spawn count, tuple shape, bounds on both sides of `sub.x`, depth floor, speed range, randomness; distance in every direction; in-place update; cull by straight-line distance incl. runs of far creatures; sonar sorted, power-scaled, depth counted; draw position, screen argument, and facing |
| **cp08_strings** | Oct 27 | 8 - More About Strings | `def` + docstring + placeholder again. Five functions behind two game features. Dive IDs: `clean_name(raw)` tidies a typed pilot name (strip, collapse whitespace, capitalize each word with an index and a slice, `"Unknown"` if blank), `make_dive_id(name, number)` builds `NR-0007` (initials, hyphen, zero-padded f-string), `parse_dive_id(dive_id)` reads it back as `(initials, int)` or `None` using negative slices and `isalpha`/`isupper`/`isdigit`. Surface transmissions: `unwrap_transmission(packet)` strips `>>...<<` with `startswith`/`endswith` and a slice (`None` if damaged), `decode_transmission(message, shift)` is a Caesar shift back using a loop over the string, `find`, `%`, and case handling. `frame()` shows `DIVE NR-0007` top right (red `DIVE ID ERROR` if the student's own functions disagree) and a provided radio that fades decoded messages on and off the bottom of the screen, so a wrong decoder shows as gibberish. Messages are event driven (a new sonar contact, light off in the dark, oxygen/hull/battery/base alerts) plus random chatter from three callers; about one friendly packet in ten is damaged to show `SIGNAL LOST` | 23 checks: name cleanup cases, ID format/padding/initials, parse valid/invalid shapes and characters and round trip, unwrap valid/damaged/inner `<>`, decode basic/wraparound/case/non-letters/shift 0, and one end-to-end check that sends UNKNOWN calls through `radio.send`/`next_packet` and decodes them at all 25 shifts |
| **cp09_dicts** | Oct 29, Nov 3 | 9 - Dictionaries & Sets | `def` + docstring + placeholder again. A field guide: provided `CATALOG` (code -> `{name, points, low, high, speed_low, speed_high}`), a `STATION_RECORDS` set, a `discovered` set, and `field_guide.dat`. Seven functions: `species_for(depth, speed)` loops a nested dict for the entry whose depth band and speed band both hold the creature (depth bands overlap, speed separates them); `census(creatures)` counts species into a dict; `scan_creatures(sub, creatures, discovered)` finds species within `SCAN_RANGE_M`, adds new ones to the passed-in set and returns them sorted (the reference solution adds each code to the set as it finds it, so repeats skip themselves, and finishes with `list.sort()` from cp07; the briefing mentions `sorted()` and `list(some_set)` as extra knowledge); `collection_score(discovered)` sums points through the dict; `compare_guides(mine, station)` returns a dict of four sets (`&`, `-`, `-`, `|`) against the station's records; `save_field_guide`/`load_field_guide` use `pickle` in binary mode, with an empty set when the file is missing. `frame()` shows the guide count and value, the station comparison counts, a NEARBY census line, and a banner when a species is found | 29 checks: species by depth and speed (edges, negative speeds, overlap), census counts with no zero entries, scan range/dedupe/sorted/mutates the set, scores, the four `compare_guides` sets (plus identical/empty guides, inputs unchanged), real pickle file, round trip, missing file, overwrite |
| **cp10_classes** | Nov 5, 10, 12 | 10 - Classes & OOP | Class and `def` lines + docstrings given. Two student classes and one function: `Creature` (`__init__` stores x/depth/speed and `kind` from cp09's `species_for`, `distance_to(sub)`, `update(seconds)`, `draw(screen, sub)` calling `engine.draw_creature(..., kind)`, `__str__`), `Sonar` (`__init__`, `update(sub, seconds)` tracks still time, `range_m(power)` with a quiet bonus), and `spawn_creatures` returning `Creature` objects. Provided: a `Game` class (all the loose globals in one object), species looks in the engine, a TRACKING line using `__str__`, the sonar range ring and quiet-bonus HUD | 25 checks: attributes and `kind` (via `species_for`), distance with depth, update mutates in place and objects stay independent, `__str__` format and rounding, `draw` position/facing/kind (engine call recorded), Sonar init/still time/reset on x or depth/`STILL_MOVE_M`/cap/power, spawn objects/sides/limits |
| **cp11_inheritance** | Nov 17 (due with cp10) | 11 - Inheritance | Class and `def` lines + docstrings given. Three small subclasses of cp10's `Creature` and one function: `Jellyfish` (`__init__` with `super()` adds `anchor_depth` and `age`; `update` calls `super().update` then bobs with `math.sin`), `Anglerfish` (`draw` calls `super().draw` then `engine.draw_glow`, bigger when the sub is within `LURE_NEAR_M`), `Leviathan` (`__init__(x, depth, speed, prey)` adds `prey` and `cruise_speed`, `is_hunting()` is light on and within `HUNT_SIGHT_M`, `update` swims at `HUNT_SPEED` and sinks at `HUNT_SINK` toward the sub, else back to cruise, then `super().update`), and `make_creature(x, depth, speed, sub)` choosing the class by `species_for` (if/elif ladder). `spawn_creatures` is given with one line to change. Provided: carried cp10 `Creature` and `Sonar` above the YOUR CODE block (a subclass needs its parent defined first), `nearest_hunter` using `isinstance`, a red edge warning, a HUNTING line, and an UNKNOWN radio line | 20 checks (5 points each): subclass and inherited attributes, `anchor_depth`/`age`, sideways drift plus age, bob range and start, angler still drawn as a creature, glow size far and near, Leviathan attributes, inherited `distance_to` and `__str__`, `is_hunting` light and range, hunting left and right, depth chase up and down, return to cruise speed, `make_creature` classes and plain species and passed values, `spawn_creatures` classes and limits, one loop over a mixed list |
| **midterm_project** | after cp07, plus a buffer class period | Modules 1 to 7 | A feature of their own that runs during the dive, about 35 lines or more, using two different major ideas from functions, lists or tuples, files, and exceptions, plus a video of at least 7 minutes that explains every line | `check.py` only finds crashes (see "The two projects") |
| **final_project** | last two weeks | Modules 1 to 11 | The same, about 60 lines or more, two different major ideas from classes, inheritance, lists or tuples, dictionaries or sets, files, strings, and functions, plus a video of at least 10 minutes | `check.py` only finds crashes |

The comprehensive final exam is separate from the projects. (cp12, recursion, was dropped after Fall 2026.)

### Concept-scaffolding rule

Before Module 5, students never write `def` - the `def` line is pre-written and
they fill the body. Before Module 7 they never see a list literal in *their*
region; before Module 9, no dict literal in their region. The engine and the
provided parts of `main.py` absorb everything the class hasn't reached yet.

Carried-over sections only ever use constructs from the module that first
introduced them, so pasting last week's own code in is always within reach. The
cp02 intake sits in an `if __name__ == "__main__":` block from cp03 on; that line
is labelled "provided boilerplate, more on it later" and students just write the
intake indented beneath it (one extra indent vs. how they wrote it in cp02).

### Hint-fading rule

Briefing hints should get *less* helpful as the semester goes on - fading
scaffolds, not the same hand-holding all 12 weeks. Tie it to phase, not to each
individual checkpoint:

| Phase | Checkpoints | Modules | Hint style |
|---|---|---|---|
| Syntax scaffolding | cp02-cp04 | 2-4 | Near-literal on *values*: exact rules/thresholds as a table, a worked micro-example, and any brand-new engine API named explicitly (they can't guess `engine.draw_ring` exists). Not near-literal on *logic*: describe what a loop/condition needs to do in prose, don't hand them the assignment lines to copy. (cp04's `draw_sonar_rings` was rewritten from a literal code block to this prose style after review - see note below.) |
| Concept pointers | cp05-cp09 | 5-9 (Functions, Files, Lists, Strings, Dicts) | Name the right tool or pattern ("you need something that builds a list one item at a time - which list method does that?"). No ready-to-paste code. |
| Debugging prompts | cp10-cp11 | 10-11 (Classes, Inheritance) | Socratic only - "what does printing X right before the return show you?" No syntax at all. Fewer hints too (1-2, not 4-5). |
| Final project | - | - | No built-in hints - office hours / discussion board is the hint. |

What does **not** fade: `check.py`'s `[FAIL] ... (got X, expected Y)` output.
That's diagnostic feedback, not a spoiler - it's the safety net that keeps this
from stranding anyone even as the prose hints get terser.

### Two drawing surfaces - keep this straight when building cp05+

Inside `frame(sub, screen)`, anything drawn straight onto `screen` is *world*
content: `_draw_darkness()` runs right after `frame_fn` returns, so it gets
covered/dimmed once you're deep and outside the light radius. That's exactly
what you want for creatures later on (Module 7+) - the light should have to find
them.

Status readouts are the opposite: they should read like cockpit instruments, not
things you see through the window, so they must stay visible in total darkness.
`draw_hull_status()`, `draw_tick()`, and the new `draw_hud_text()` all render
onto a separate transparent `_state.hud_surface` that the engine composites back
on top *after* `_draw_darkness()`. Use `draw_hud_text()` (not `draw_text()`) for
any new dashboard-style readout a checkpoint adds inside `frame()` - `draw_text()`
targets whatever surface you hand it (normally the world `screen`), so calling it
directly from `frame()` will get swallowed by the dark the moment depth ramps up.
This was the cp03 bug: the HULL/O2 status was drawn with `draw_text(screen, ...)`
inside `frame()`, so it rendered before `_draw_darkness` and got covered.

### Horizontal movement - what it's for, and where it's going

cp05 adds `A`/`D` (`sub.moving_left`/`sub.moving_right`, applied in
`_update_systems` exactly like `descending`/`ascending`) as its "make this
week substantial" addition, once two manufactured functions got cut and the
checkpoint was left feeling too thin. `sub.x` already existed
("horizontal drift") but was never wired to anything; it's now a real,
unbounded world position - no floor or ceiling, matching how depth already
has no ceiling.

The sub stays pinned at screen center; `_draw_submarine` and `_draw_darkness`
were changed to stop offsetting by `sub.x` (they used to, which used to make
the sub visibly slide across a static background - backwards from the
scrolling-world model). The world scrolls past it instead, the same mental
model vertical movement already uses. New `world_x_to_screen(sub, world_x)`
mirrors `world_y_to_screen` and is **not used by anything yet** - it's there
for Module 7, when creatures get a fixed `(x, y)` in the world and need to
scroll past the same way everything else does. This is the same
"build the instrument now, cash it in later" pattern as cp04's sonar range.

The one thing that needed solving to make sideways movement visible *this
week*, before creatures exist to prove it's real: `_draw_background` is a
pure vertical color gradient with zero horizontal variation, so scrolling
it literally shows nothing. Fix was to reinterpret the existing snow
particles' stored x as a world coordinate (they already existed, already
had per-particle positions, already updated every frame) and draw them via
`world_x_to_screen(...) % WIDTH`, tiling every `WIDTH` pixels - a working
parallax cue today, using infrastructure that was already there, without
needing to invent new background art.

This is an `engine.py` change, made by the instructor, not a student
hand-off - fully consistent with retiring the ownership-migration plan
above. `handle_controls()` only sets the two flags, mirroring the existing
`S`/`W` lines exactly; all the rendering and physics-application
complexity stays engine-side, same as `draw_ring`/`play_tone` before it.

`_draw_base_hud` now also shows a `POSITION` line right under `DEPTH`
(`f"POSITION {sub.x:+7.1f} m"`, signed so students can tell left from
right at a glance), pushing `depth_zone_name`/`TARGET`/`BALLAST` down one
row each (94/112/130/148). This is passive display, not student-written -
no checkpoint's `check.py` covers it, since `_draw_base_hud` only ever
runs inside `engine.run()`'s real game loop, which is skipped entirely in
headless/check.py mode. Verified instead by calling `_draw_base_hud`
directly against a real (non-None) headless `pygame.Surface` with
`draw_text` mocked, for both a positive and a negative `sub.x`.

The point of exposing this now: it's the player-facing half of a
navigation mechanic, the other half being the recharge base and
`distance_to_base()` (see below) - and the same groundwork pays off
again later for a planned sonar/creature alert that names a world x
(e.g. "Large Creature at x 500"), which the player will read against
this same `POSITION` line. Same "build the instrument now, cash it in
later" move as `world_x_to_screen`. `sub.x` exists in every checkpoint
via the shared `Submarine.__init__`, but only reads as "0.0" until
cp05's sideways movement gives it something to show.

### The odometer (`format_distance`) - why cp05 got a third function

Even with sideways movement added, cp05's two functions were still mostly
transcription (copy from Checkpoint 4) plus two one-line mirrors of the
`S`/`W` pattern - not much genuinely new thinking. Rather than invent a
third function that decomposes existing logic (the `alert_color`/
`current_alert` mistake from earlier in this checkpoint's history), the fix
adds a genuinely new mechanic tied to the movement feature itself: the
engine now tracks `sub.total_drift`, a running total in meters of sideways
distance covered in *either* direction (both `moving_left` and
`moving_right` add to it in `_update_systems` - it never nets out to zero
the way `sub.x` does, verified directly: 10s right then 10s left leaves
`sub.x == 0.0` but `sub.total_drift == 1200.0`).

Turning that number into something displayable - "340 m" below 1000,
"1.2 km" at or above - needs real, novel `if`/`else` logic with no
Checkpoint 4 source to copy, unlike everything else in this checkpoint.
`format_distance(meters)` is that function: value-returning, called from
inside `draw_dashboard` (function-calling-function, squarely a Module 5
concept), and displayed as a dashboard line, bottom-right, mirroring the
hint line's bottom-left position. `check.py` tests it directly (two
boundary cases) in addition to checking the rendered line. This is the
kind of "new" cp05 was missing: not a thinner slice of existing code, but
a small self-contained feature that happens to exercise exactly the
write-a-function skill Module 5 is about.

### The recharge base (`distance_to_base`) - cp05's fourth function

Once `POSITION` existed, the natural next question was "toward what?" -
raw coordinates aren't interesting without something to navigate to. The
first attempt at an answer was an arbitrary single-point "dive site"
(`sub.target_x` + `heading_to_target()`, direction word and all) - cut
after feedback that a random exact coordinate that does nothing on
arrival is thematically empty. It's replaced with something that actually
does something: a circular recharge base. `Submarine.__init__` now sets
`sub.base_x`, `sub.base_depth` (both randomized, so the base sits
somewhere different in both dimensions each dive) and `sub.base_radius`
(fixed at 120m). Stepping inside the circle - measured as real
straight-line distance, so depth counts exactly as much as sideways
position, not just an x-only check - flips `_update_systems` from
draining oxygen/power to refilling them (8%/s oxygen, 6%/s power, both
capped at 100). Hull decay is untouched either way; the base recharges
consumables, it doesn't repair damage.

**Revision:** originally the Euclidean distance itself lived engine-side
(`engine.distance_to_base_edge(sub)`, reasoned as scope creep for a "how
do I write a function" checkpoint), with `distance_to_base(edge_m)` doing
nothing but a threshold check on a number the engine had already handed
it - correctly called out as too thin an extension to be worth its own
function. sqrt-based 2D distance turned out not to be too much for
Module 5 after all. The engine's copy is now `_distance_to_base_edge`
(private, used only inside `_update_systems` for the actual recharge
mechanic - engine logic can't depend on student code being correct or
even present). Students now write `distance_to_base(sub)` in full:

```
dx = sub.x - sub.base_x
dy = sub.depth - sub.base_depth
distance = (dx ** 2 + dy ** 2) ** 0.5
edge_m = distance - sub.base_radius
```

then the same `edge_m <= 0 -> "IN RANGE"` / `format_distance(edge_m)`
branch as before. Taking `sub` as the parameter (rather than a
pre-computed `edge_m`) is deliberate - it reads five different values off
one object, which is exactly the case for passing the object itself
rather than unpacking it into five parameters. `check.py`'s direct test
now positions the sub off-axis in *both* `x` and `depth` at once (a
90/120/150 triangle), so an implementation that only checks one axis - an
easy mistake once the full formula is student-written - fails clearly
instead of accidentally passing on the old x-only-shaped test.

That reuse still matters: `format_distance` is called from two different
places (`draw_dashboard` directly, and from inside `distance_to_base`),
which is what keeps it a real function rather than a repeat of the
`alert_color`/`current_alert` mistake - a function with only one caller
and no duplication removed. Deliberately, the engine's own always-on HUD
never reveals raw `base_x`/`base_depth` anywhere - only the student's own
`draw_dashboard`, via a correct `distance_to_base()`, tells the player how
close they are. That's what makes writing the function worth doing
instead of ornamental.

Verified end-to-end, not just via `check.py`: ran the real `_update_systems`
loop, confirmed oxygen/power drain outside the base and refill (capped at
100) inside it; then simulated drifting toward a random base position for
the exact number of frames needed to reach it, confirming the edge
distance shrank throughout, hit exactly `"IN RANGE"` at the boundary, and
both consumables climbed from there while stationary inside. `check.py`
still 21 checks (two `distance_to_base` boundary cases, one for the
rendered `BASE` line, line-count check at 5); solution still 21/21, blank
stub still 0/21, no regressions on cp02/cp03/cp04.

The base was invisible on screen until now - `check.py`/the dashboard
readout were the only way to know it existed. `_draw_recharge_base`
(engine.py, purely visual, no student involvement) fixes that: converts
`(sub.base_x, sub.base_depth)` to a screen position via the existing
`world_x_to_screen`/`world_y_to_screen`, then draws a small marker circle
plus a glow using the pre-existing `draw_glow()` helper (the same additive
soft-glow function already used elsewhere, not new code). Drawn *after*
`_draw_darkness`, same placement as `_draw_target_line` - deliberately, so
it reads as "the base emits its own light and stays visible regardless of
how dark it is nearby," rather than being swallowed by the murk the way an
unlit object would be. Explicitly kept simple per instructor direction -
"doesn't need to be anything graphically detailed" - real visual design
is deferred to whenever recharge bases become their own class. Skips
drawing entirely once far enough off-screen (cheap bounds check before any
blit). Verified with direct pixel sampling (marker color exactly matches
at the computed screen position; glow visible partway out; untouched
black further away; off-screen case draws nothing), and by running the
*real* (non-headless-skip) drawing pipeline for 120 frames with the dummy
SDL driver to confirm nothing crashes outside the check.py fast path.

**Four attempts to get this right (post-launch):** reported symptom was
"in range" over a much taller depth interval than horizontal interval,
and (once that was narrowed down) the `BASE` readout reporting distances
that didn't match real depth differences shown by the `DEPTH` ticks.

1. First guess: a speed mismatch (`drift_speed` 60 vs `dive_rate`/
   `rise_rate` ~20-24). Wrong - reverted. Speed has nothing to do with a
   static boundary check.
2. Second guess: scale the depth term inside `distance_to_base_edge` by
   `PIXELS_PER_METER` to match screen space. Fixed the *visual* mismatch
   but broke the *number* - silently multiplied every real depth
   difference by 4 before displaying it (100m read as "400 m"),
   contradicting `DEPTH`/`POSITION`. Wrong - reverted.
3. Third attempt: keep `distance_to_base_edge` honest (real, unscaled,
   symmetric meters), and instead draw the base as an ellipse
   (`rx = base_radius`, `ry = base_radius * PIXELS_PER_METER`), reasoning
   that a true circle in real meters legitimately *looks* like an ellipse
   once rendered through the screen's mismatched axis scales. Technically
   consistent with the number, but produced a visibly stretched oval on
   screen, which is exactly what a "simple glowing marker" shouldn't need
   to justify. Also reverted, once it was clear the fix belonged in the
   renderer, not in either the math or a compromise shape.
4. The actual fix: `world_x_to_screen` was the real gap all along - it
   never scaled by `PIXELS_PER_METER` the way `world_y_to_screen` always
   has, meaning a real meter of depth and a real meter of sideways
   position were never drawn as the same number of screen pixels, for
   *anything* in the engine, not just the base. Fixed `world_x_to_screen`
   to scale consistently with `world_y_to_screen`. `distance_to_base_edge`
   didn't need to change at all - it was never the problem, and stayed on
   real meters throughout. `_draw_recharge_base` now draws a plain circle
   again (`r = base_radius * PIXELS_PER_METER`, applied to both axes via
   the now-consistent conversion), which is both visually a circle and
   exactly matches what `distance_to_base_edge` checks, with no ellipse
   or special-casing needed anywhere.

Verified: the distance number is unaffected by the rendering fix (still
"100 m" for a 220m real depth difference against a 120m radius, still 0
for a 120m offset on either axis alone) - confirming this really was a
pure rendering bug, decoupled from the math the whole time. Pixel-sampled
the redrawn circle and confirmed identical hit patterns on both axes (a
true circle, not stretched). Re-ran the real (non-headless-skip) drawing
pipeline for 300 frames, including `_draw_snow`'s parallax scroll (also a
`world_x_to_screen` consumer, now visually faster since it scales with
the same factor) - no crash, nothing else depends on the old unscaled
behavior. No `check.py` regressions through any of the four attempts,
since nothing there depends on `drift_speed`, `distance_to_base_edge`'s
input scale, or `world_x_to_screen`.

### The dive log (`save_dive_log`/`load_dive_stats`/`save_best_dive`) - cp06's design

Module 6 is Files & Exceptions, not Functions, so the `def` lines are
given back this week - cp05's bare-comment "write your own def line"
was a one-time device tied specifically to a module that teaches
defining functions, not a permanent ratchet. First draft of this
checkpoint actually still wrote the spec as a comment block above real
code (cp05's style) even though the signatures were being handed over
anyway - caught in review as pointless: if the header's given either
way, it belongs as an actual `def` line with a real docstring, not a
comment pretending it isn't there yet. Now it's back to exactly cp04's
shape: a real `def`, a docstring that names the tool/pattern without
handing over the formula (`os.path.exists()`, `try`/`except
FileNotFoundError`, append vs. write mode), and a placeholder body
(`pass`, or `return 0, 0.0, 0.0, 0.0`) so the file still runs even
untouched.

`engine.run()` now `return sub` at the very end (after `pygame.quit()`),
instead of returning nothing. That's the only engine.py change this
checkpoint needed - `main.py`'s `if __name__` block already captures it
(`sub = engine.run(frame)`) and passes `sub.depth`/`sub.alive` to both
save functions, all in code that's *provided*, not part of the YOUR CODE
section - students only write what happens inside the three functions
themselves, not the wiring that calls them. `HEADLESS` mode now
`return None` explicitly instead of falling off the end.

Three functions, not two - added after review that two was thin once the
`def` lines were being handed over anyway. Two changes, both aimed at
making the file operations themselves richer rather than just re-testing
the same read/write shape three times:

- `load_dive_stats` no longer returns a single "best depth" - it returns
  `(count, average, minimum, maximum)`, a 4-tuple, so reading the log
  means tracking four running values in one pass instead of one. Renamed
  from `load_best_depth` to `load_dive_stats` since "best depth" no
  longer describes what it returns.
- `save_best_dive` writes a *second* file, `best_dive.txt`, but not
  unconditionally - it's the deepest dive ever **survived**, so each
  call has to read the existing record back out first (same
  `try`/`except FileNotFoundError` shape as `load_dive_stats`, for a
  file that might not exist yet), compare, and only open the file in
  write mode (`"w"`) when this dive is both `alive` and deeper than
  what it read. First draft of this second function was
  `save_last_summary` - an unconditional-write snapshot of the most
  recent dive. Caught in review as pointless: it just restates data
  already sitting in `dive_log.csv`'s last row, so it wasn't a real
  second use of files, just a second file. `save_best_dive` fixes that -
  it's a read-compare-then-*maybe*-write, which is a genuinely different
  shape from `save_dive_log`'s unconditional append, and the record it
  tracks isn't derivable from a single row of the log the way "the last
  dive" was.

Two distinct file-handling ideas stayed assigned to two distinct
functions, on purpose. `save_dive_log` decides whether to write a header
using `os.path.exists()`, a plain check, since appending never raises
`FileNotFoundError` (append mode creates the file). `load_dive_stats`
decides whether the file exists at all using `try`/`except
FileNotFoundError` around the actual read, which does raise if the file
isn't there. Giving both problems to one function would blur the
distinction Module 6 is actually about.

A later pass added a second exception type to `load_dive_stats`, since
Module 6 is "Files & Exceptions" and `FileNotFoundError` was the only
one in play. Each row's depth field is converted with its own
`try`/`except ValueError`, skipping that row instead of crashing the
whole read on one corrupted line. `check.py` writes a test log with a
bad depth field by hand (not through `save_dive_log`, which would
never produce one) and checks that the two valid rows around it still
get counted correctly.

`check.py` never touches the real `dive_log.csv`/`best_dive.txt`; every
test passes an explicit test-only path, reset with `os.remove` before
the tests that need a clean slate. This matters because a student
running `check.py` locally, after having actually played the game for
real, would otherwise have their own genuine dive history clobbered by
the grader on every run. The three depths logged in the stats test (100,
500, 250, in that order) are deliberately out of order, so an
implementation that only checks the first or last row, rather than
tracking a running count/total/min/max, fails clearly. One structural
fix made along the way, in two places: grouping several assertions
under one shared `try` collapses them into a single pass/fail when the
call under test raises early (a no-op stub never creates the file, so
every subsequent read raises), which shrinks the denominator `check.py`
reports against, since `_report` scores against `len(results)`, not the
`TOTAL_CHECKS` constant. The `save_last_summary`/`save_best_dive` block
was fixed for this earlier; the `load_dive_stats` count/average/min/max
block had the same bug and went unnoticed until the `ValueError` pass
touched the same area. Both are now one assertion per `try`, matching
the shape used everywhere else in this file.

Verified beyond `check.py`: called the real (non-headless) `engine.run()`
with a faked immediate `QUIT` event and confirmed it returns an actual
`Submarine` object with real `depth`/`alive`/`pilot` values, not `None`
or a stub. Full checkpoint regression re-run afterward (the `run()`
signature change touches every checkpoint that calls it, even though none
of them capture the return value yet): cp02 2/9, cp03 9/28, cp04 2/20,
cp05 solution 21/21 (unchanged), cp06 solution 19/19, cp06 blank stub
2/19 (the two passes are `load_dive_stats`'s missing-file case and its
does-not-crash-on-a-bad-row case, both satisfied by coincidence since
the placeholder body returns `(0, 0.0, 0.0, 0.0)` without ever opening
the file).

### The creatures (`spawn`/`distance`/`update`/`cull`/`sonar_contacts`/`draw`) - cp07's design

`def` lines and docstrings are given, same as cp04 and cp06, with Tier 2 hints
(name the tool, no ready-to-paste code). The exercise is lists and tuples, not
writing signatures.

A creature is a `(x, depth, speed)` tuple in one provided list. Tuples are
immutable, which is the point: `update_creatures` can't do `c[0] += ...`, so
students loop by index and store a rebuilt tuple back. Roadmap for the same
creatures: cp09 does not change the tuple (that would break pasting last week's
code in), it derives a species from the creature's depth through a `CATALOG`
dict; cp10 makes `Creature` a class with its own `update`/`draw`/`distance_to`
and a `kind` taken from that same depth lookup; cp11 adds subclasses (Jellyfish
`JLY`, Anglerfish `ANG`, Leviathan `LEV`) that override `draw` and `update`.
Every creature currently looks the same because `engine.draw_creature(surface,
pos, facing)` has one appearance; it will gain a `kind` or style argument when
cp10/cp11 need it.

The world is endless, so there is no fixed population. Provided `frame()` keeps
a crowd of `CREATURE_TARGET` near the sub: update, cull the far ones, top up
with new spawns. New creatures start `SPAWN_MIN_DX` to `SPAWN_MAX_DX` meters to
the side. The window is 240 m wide (`WIDTH / PIXELS_PER_METER`), so 130 m is
just off screen and nothing pops in. `CULL_DISTANCE` (300 m) is larger than the
farthest possible spawn (about 270 m), so a new creature is never culled the
frame it appears. Sonar range is `SONAR_RANGE_MAX / PIXELS_PER_METER` = 120 m,
the same circle cp04's rings draw. The light is about 39 m. Density was dialed
back after playtesting: first draft was 8 creatures within 100 m of the sub's
depth, now 6 within 120 m. Measured over a 5 minute scripted flight, that
dropped sonar contacts from 47% to 32% of frames and a creature inside the
light from 25% to 17%. Changing the count alone barely moves those numbers
(everything lives in a 600 x 240 m box around the sub), so the depth spread
moved too. Still lively enough that students testing their code see something
within a few seconds.

No function here is a manufactured split. `distance_to_creature` is called by
both `cull_creatures` and `sonar_contacts`, and it is the cp05 Pythagorean
exercise again on a tuple, which is what makes indexing and unpacking the new
part. `draw_creatures` is the first use of `world_x_to_screen`, the helper cp05
built for exactly this. The engine gained one function, `draw_creature(surface,
pos, facing)`, which clips off-screen creatures itself (like `draw_tick`) and
draws on the world surface, so the dark hides creatures until the light finds
them. It was synced into every checkpoint folder; nothing else in the engine
changed.

Classic mistakes each have a check: removing items while iterating (several far
creatures in a row), Manhattan instead of straight-line distance (in both cull
and sonar), forgetting to sort, returning a new list from `update_creatures`
instead of changing it, ignoring `sub.x` when spawning, spawning on only one
side, using lists instead of tuples, no depth floor, ignoring `sub.power`, and
a constant facing. The check reads the constants from the student's own
`main.py` (`getattr`, with the shipped values as fallback), so tweaking
`CULL_DISTANCE` for fun doesn't fail the grader. `attempt()` wraps each
assertion so a crash is one fail and the denominator stays 22. `spawn()` raises
unless it gets a list of the requested length, so an empty placeholder can't
pass a vacuous `all([])`.

Verified: solution 22/22, blank stub 0/22, the ten mutants above all caught, the
untouched stub `main.py` runs 120 frames in the real loop without crashing, and
the solution flies a 60 s real-loop run (dummy video driver) with creatures
spawning, drifting, being culled, and the CONTACTS line updating.

### Dive IDs and transmissions (`clean_name`/`make_dive_id`/`parse_dive_id`/`unwrap_transmission`/`decode_transmission`) - cp08's design

Short chapter, so five small functions rather than six, and no new engine code.
`def` lines and docstrings are given with Tier 2 hints: name the tool (a method
that splits at whitespace, `startswith`/`endswith`, negative slices) and never
the line. Two features, both visible from provided `frame()` so nothing needs
pasting back after a student replaces an earlier section (the cp06 lesson: lines
added to the cp02 intake got lost when students pasted over it):

- A dive ID (`NR-0007`) built from the cleaned pilot name and the next dive
  number (`load_dive_stats()[0] + 1`, read once on the first frame), shown top
  right under the engine's own PILOT line. The engine prints the name as typed,
  so a messy `  nova   RAE ` visibly differs from the clean ID. `parse_dive_id` is
  the round trip: `frame()` runs the ID through it and turns the text red with
  `DIVE ID ERROR` when the student's own two functions disagree.
- A radio. The machinery lives in a separate provided file, `radio.py`, shipped
  next to `engine.py` from cp08 on (canonical copy at the repo root, synced by
  `tools/sync_engine.py` into every checkpoint folder that already has one;
  `tools/grade.py` copies it into its temp directories). It scrambles each
  message with a random shift (`encode_message`, the inverse of the student's
  decoder), wraps it in `>>...<<`, queues it, and fades it in over 1.2 s, holds
  for about 3 s plus 0.07 s per character, and fades out over 1.8 s, using a new
  optional `alpha` argument on `engine.draw_text` and `draw_hud_text`. All of its
  state is private to `radio.py`, so `main.py` has no radio globals. It holds the
  three callers' lines as `(shallowest depth, when, text)` tuples; a line can
  require the light on or off, or a creature in sonar range, and can use
  `{DEPTH}`, `{DIST}`, `{SIDE}`. The last four random lines are remembered so
  they do not repeat. A message arrives with a quiet chime (`engine.play_tone`): a high blip for
  SURFACE, a lower one for LANTERN-7, a dull thud for `SIGNAL LOST`, and for UNKNOWN two tones a
  few hertz apart that beat against each other. While UNKNOWN is on screen the edges of the
  screen flicker red (`engine.draw_vignette`, a new helper that tints the dashboard layer, so it
  also shows in total darkness; strongest in the first 0.4 s).

  `main.py` keeps the part that is about the game and about the students' code,
  in a short "Provided: what the radio says, and when" section (`radio_events`)
  plus a visible glue block inside `frame()`: take `radio.next_packet()`, run it
  through the student's `unwrap_transmission` then `decode_transmission` (a
  `None` from unwrap becomes `SIGNAL LOST`), and `radio.show()` the text. That
  glue is the answer to "where does my code run?". What triggers a message:
  - things on screen: the first sonar contact after a quiet spell ("SONAR SHOWS A
    CONTACT 107 M TO YOUR RIGHT", using the nearest creature's real distance and
    side), a creature close by while the light is off in the dark, oxygen LOW and
    CRITICAL, past the hull rating, low battery, entering the recharge base (all
    through `radio.alert`, which fires each time the condition turns true, so
    recharging at the base and running low again later warns you again, with a
    cooldown so a value flickering at its limit does not spam), and a start
    message (once, `radio.send_once`) that addresses the pilot by `clean_name`
    and `this_dive_id`, so a broken student function shows up in the story;
  - random chatter every 35 to 70 seconds (skipped if the radio is busy; alerts are urgent and jump the queue). The caller is chosen by depth:
    SURFACE (friendly), LANTERN-7 (a research sub that went silent, from 150 m,
    increasingly desperate), and UNKNOWN (from 300 m, more often the deeper you
    go, capped at 60%).
  UNKNOWN is the hidden threat. Its packets are never damaged (the only clear
  signal down there), it flickers while it fades, it comments on the light
  ("THE LIGHT IS LOVELY. KEEP IT ON." / "WHY DID YOU TURN IT OFF? I WAS
  WATCHING."), claims the small creatures are its eyes by pointing at a real one
  on screen, and escalates through depth to "I AM BELOW YOU." Friendly packets
  are damaged 10% of the time and show `SIGNAL LOST`, which is the reason
  `unwrap_transmission` returns `None`.

Roadmap for the radio: cp10/cp11 add the Leviathan as a real object. Swap the
depth-only escalation for its actual distance and bearing (a `threat` lookup in
`pick_chatter` and `update_radio`), so UNKNOWN can say where it really is and
get louder as it closes in, send a warning when it starts to hunt the light, and
go silent when it loses you. Other enemies (an angler lure, a jellyfish swarm)
can get their own callers and lines the same way, and cp09's species codes can
feed the lines ("A GULPER EEL TO YOUR LEFT"). The `when` tags and the queue
already support this without changing anything the students write.

Why `radio.py` and not more code in `main.py`: the first version put about 200
lines and ten globals of provided radio code in `main.py`, and the five functions
students write were a small part of the file with no obvious link to the rest. A
separate file keeps `main.py` about the same size as cp07. Until Module 10 a
class would be code students cannot read yet, so it is a plain module with
private state. At cp10, once students have written `Creature`, turn it into a
provided `class Radio` and move `creatures`, `dive_id`, `discovered` and the
banner state into one provided game-state class, so later `main.py` files have
one object instead of loose globals. Students can then read `Radio` as a second
worked example of a class.

Student-bug guards in the provided code: a function that forgets its `return`
used to crash inside `frame()` or `radio.py`, which the student did not write, and
`dive_id = None` doubled as "not built yet", so a `make_dive_id` returning `None`
re-read the dive log 60 times a second. Now a separate `dive_id_ready` flag is used
(and the global is named `this_dive_id`, so it is not shadowed by the
`parse_dive_id(dive_id)` parameter), a non-string from `clean_name` is treated as
empty, a non-string from `decode_transmission` shows "(your function returned no
text)", and a bad ID shows the red `DIVE ID ERROR`. A real exception inside the
student's own function still gives a normal traceback in their code.

### Should `main.py` keep every earlier checkpoint?

For now, yes: that is how a student's own code ends up as the game by December,
and a late joiner still gets a runnable file. The cost is length (about 600 lines
at cp08, heading for 800 or more by cp12). Mitigations in place from cp08: each
carried section is wrapped in `# region` / `# endregion` so VS Code can collapse
it, and anything provided rather than carried (the radio) lives outside
`main.py`. Revisit at cp10, when classes give a natural split: provided classes
and anything students no longer touch can move to their own files, and
`main.py` keeps the functions students are meant to own.

Gaddis ch. 8 covers indexing, slicing (including negative), the `is` tests,
`startswith`/`endswith`/`find`/`replace`, `upper`/`lower`/`strip`, and `split`.
It does not cover `capitalize`, `title`, `join`, `ord`, or `chr`, so none of
those are needed: capitalizing a word is an index plus a slice, and the shift
uses `ALPHABET.find`. `:04d` is the one format specifier from outside the
chapter, and the docstring points at it as the same family as `:.2f`.

Checks (23) use `attempt()` per assertion. The 23rd runs the real `radio.py` packets through the student's `unwrap_transmission` and `decode_transmission` at every shift, so a decoder that passes the hand-picked cases but fails one shift is still caught (UNKNOWN is used because its packets are never damaged). Placeholders are chosen so the blank
stub scores 0/22 (`parse_dive_id` returns `("", 0)`, not `None`, and the other
placeholders return `""`), and every positive case is paired with something the
stub cannot satisfy. Eighteen mutants were run (no lowercasing, title only first
word, blank name returns empty, no padding, first word only, lowercase initials,
number left a string, missing upper/digit/hyphen checks, length guard, start-only
and end-only unwrap, `strip("<>")`, forward shift, no wraparound, case dropped,
non-letters dropped). Three survived at first and the tests were tightened (a
lower case name for `make_dive_id`, 4-character strings for `parse_dive_id`, and
a message that starts and ends with `<`/`>` for `unwrap_transmission`), after
which all were caught. Solution 22/22, stub 0/22, real-loop smoke runs of both
(dummy video driver) with screenshots.

### cp08 check tightened after Fall 2026 (202630)

During grading we found `check.py` missed two edge cases: `unwrap_transmission` using
`lstrip`/`rstrip` (so `>>>HELLO<<<` loses its extra `>` and `<`, against the spec's "keep
everything in between exactly"), and `parse_dive_id` accepting `@` or `[` as an initial
(a loose ASCII range). The repo `check.py` now tests both (`>>>HELLO<<<` -> `>HELLO<`,
`>><<<` -> `<`, and `@R-0007`/`R[-0007` -> `None`), still 23 checks. The check used in 202630
is saved as `archive/cp08_check_202630.py`; copy it over `checkpoints/cp08_strings/check.py`
to regrade that term's students exactly as graded. Under the new check, Fusek, Gerald, and
Spencer would each lose a point; their 202630 grades were left alone.

### The field guide (`species_for`/`census`/`scan_creatures`/`collection_score`/`compare_guides`/`save_field_guide`/`load_field_guide`) - cp09's design

`def` lines and docstrings given again. The creature stays a `(x, depth, speed)`
tuple, so cp07's functions still paste in. Species is a pure function of depth
AND speed, which is how bands can overlap without storing a species field (that
would change the tuple and break pasted cp07 code). `CATALOG` is a dict of dicts
(`name`, `points`, `low`, `high`, `speed_low`, `speed_high`), and a creature belongs
to the entry where `low <= depth < high` and `speed_low <= abs(speed) < speed_high`.
Eight species in a depth-by-speed grid (drifters under 2 m/s, swimmers 2 or more):

| Depth (m) | Drifters | Swimmers |
|---|---|---|
| 0-250 | `JLY` Glass Jelly (10) | `SQD` Lantern Squid, 0-400 (20) |
| 250-700 | `ANG` Lure Angler (35) | `SQD` until 400, then `VIP` Viperfish 400-900 (50) |
| 700-1200 | `GUL` Gulper Eel (70) | `VIP` until 900, then `FNG` Fangtooth 900-1200 (80) |
| 1200+ | `LEV` Leviathan (150) | `PHT` Phantom Shark (120) |

The bands partition every (depth, speed) pair exactly once (verified by brute force),
so there is never an ambiguous or empty result. Overlap and randomness come from
`spawn_creatures`, which already gives each creature a random speed: the species mix
at a depth changes every dive. The hull is rated for 1000 m, so the 1200+ species
are deliberately beyond the rating: the last ones are a gamble, not a stroll. The
codes line up with cp11's subclasses (cp10's `Creature` will store a `kind` chosen
by this same depth-and-speed rule at spawn).

Dictionaries do the lookup (`species_for`, `collection_score`) and the counting
(`census`, with the add-the-key-first step). Sets do `discovered`: `scan_creatures`
mutates the set it is handed and returns the new codes sorted, which is also the
only reliable way to test an unordered set. `compare_guides` is the set-math
function: it compares `discovered` against the provided `STATION_RECORDS`
(`{"JLY", "SQD", "ANG", "VIP"}`, the shallow species) and returns
`{"confirmed": mine & station, "new_to_science": mine - station,
"leads": station - mine, "all": mine | station}`. `pickle` covers section 9.3:
`save_field_guide`/`load_field_guide` write and read a whole set in `"wb"`/`"rb"`
mode, so progress persists between runs and the guide fills in across dives. A
missing file raises `FileNotFoundError`, the cp06 pattern again.

Wiring lives in `frame()`: the set is loaded on the first frame (and replaced
with an empty set if a placeholder returns something else, so the untouched stub
still runs), saved whenever a scan finds something, and shown as `FIELD GUIDE
n / 8`, `GUIDE VALUE`, three station lines (`STATION CONFIRMED`, `NEW TO SCIENCE`,
`STATION LEADS`, read through the provided `report_count` helper), a `NEARBY` census
line (only creatures sonar can hear, so it doesn't spoil species the player hasn't
met), and a banner queue: each new species gets its own three second banner with a
short fade, species the station has no record of carry a `NEW TO SCIENCE` tag, and
finding the last species queues a `FIELD GUIDE COMPLETE` banner. Banners stacked up
by back-to-back finds wait their turn instead of replacing each other. Saving from
`frame()` instead of after `engine.run()` keeps it out of the cp02 section students
paste over.

Student-bug guards, same idea as cp08: a `scan_creatures` result that isn't a list
or holds codes not in `CATALOG` is ignored, a `census` result that isn't a dict is
treated as empty, and a `compare_guides` result that isn't a dict (or has missing or
non-set values) counts as 0, so a wrong return type shows a quiet HUD instead of a
traceback in `frame()`. Exceptions raised inside a student's own function still
surface normally.

Radio tie-in: `discovery_events(found, complete)` (provided) has SURFACE log each new
species ("GULPER EEL, NEW TO SCIENCE."), adds "THE GUIDE IS COMPLETE." when the set
covers `CATALOG`, and if the Leviathan is found, `UNKNOWN` adds "THAT ONE IS STILL
SMALL." These are urgent sends so a rare event is never lost to a full queue. It is
one SURFACE message per discovery on purpose: each radio message holds for several
seconds, so a separate station message made the Leviathan line arrive 20+ seconds late.

`check.py` swaps in reference `species_for` and `distance_to_creature` for the
census and scan tests, so one bug does not fail several checks. It writes the
pickle file to a temp directory and reads it back with `pickle.load` itself, so a
text file that merely looks right fails. 29 checks; a mutation run (no `abs`,
inclusive speed or depth upper edge, `>` on the low speed edge, depth-only species,
depth-only census or scan, unsorted scan, wrong scan range, `compare_guides`
mutating its input, swapped leads, `&` instead of `|`, lists instead of sets, wrong
points, `None` for a missing file) lost points on every mutant. Solution 29/29,
stub 0/29, and headless real-loop runs discovered species with the expected
banners, `NEW TO SCIENCE` tags, station HUD counts, radio lines, and a completed
guide.

`engine.depth_zone_name` still draws the SUNLIT/TWILIGHT/MIDNIGHT/ABYSSAL label.
Its docstring used to promise a Module 9 rewrite; that line was removed because
the species bands, not the zone names, are what cp09 teaches.

### Classes (`Creature`, `Sonar`, `spawn_creatures`) - cp10's design

Roadmap and choices (agreed with the instructor): two student classes, `Creature`
and `Sonar`, plus `spawn_creatures` rebuilt for objects, about nine short methods.
`Game` is a provided class, not a student one, and `Radio` stays a module for now
(converting it is deferred). cp11 is a lighter addendum due at the same time as
cp10 (subclasses of `Creature`), so cp10 carries the heavier lift.

Chapter 10 mapping: 10.1 is the briefing's opening (procedural tuples and parallel
functions vs. an object that owns its data), 10.2 is `__init__`/`self`/attributes/
methods/`__str__`, 10.3 is lists of objects (`spawn_creatures`, the provided
`Game.creatures`) and passing objects to methods (`distance_to(sub)`), 10.4 is the
"Why these two classes?" paragraph (find the things, what they know, what they do).
No UML or CRC cards, no name-mangled private attributes, no accessors/mutators
(pickling a custom object adds little over cp09's set, so it is skipped). Not used:
class attributes, `@property`, inheritance (cp11).

Pasting: the creature stops being a tuple, so cp07's functions and cp09's `census`
and `scan_creatures` no longer paste in. The carried cp09 references were rewritten
to read `creature.kind` and call `creature.distance_to(sub)` (so they use the
student's own class), the cp07 region was dropped (its jobs are methods now), and
the briefing and docstring say so plainly. Carried cp08 and earlier are unchanged.
Most students pick up from the provided file anyway.

Species looks: `engine.draw_creature(surface, pos, facing=1, kind="")` is now
engine 1.2 with a distinct look per code (jelly bell with swaying tentacles, orange
squid, angler with glowing lure, viperfish, gulper eel with a glowing tail, fangtooth,
a large dark Leviathan with a red eye, pale Phantom Shark); an unknown or empty kind
gets the old plain fish. `radio.py` now requires engine 1.2 (older checkpoints in the
repo were re-synced to it; the copies already on Canvas still say 1.1). The off-screen
skip margin grew to 130 px so the Leviathan does not pop in.

Stay-still sonar (the "reward being quiet" idea): `Sonar.update` accumulates
`still_seconds` while the sub moved less than `STILL_MOVE_M` (0.01 m) since the last
frame, and resets it to 0 on any movement, sideways or in depth. `range_m(power)` is
`base * power / 100 * (1 + QUIET_BONUS * min(still / QUIET_SECONDS, 1))` with
`QUIET_SECONDS = 6` and `QUIET_BONUS = 0.5`, so a base of 120 m gives 150 m after 3 s
and 180 m after 6 s. The provided frame uses it for the CONTACTS count, the NEARBY
census, the radio's "contact" and chatter distances, and a dim ring drawn at the real
range. The left HUD shows `SONAR RANGE` and either `QUIET BONUS +n%` or `HOLD STILL FOR
MORE RANGE`. Creatures spawn 130 to 240 m out, so the quiet bonus (up to 180 m) is
the difference between hearing a spawn and not. The radio's exact distances were left
alone on purpose (students wrote that earlier). Ideas for cp11: the Leviathan hunts
the light or the sub's noise, and `UNKNOWN` gets louder when the sub is moving.

`Game` (provided) holds `creatures`, `sonar`, `discovered`, the dive ID and the banner
queue, and has `step_creatures` (update, cull, spawn), `sonar_range`, `add_banner`,
and `draw_banner`. It is created on the first `frame()` (a module-level `game = None`),
because it needs the student's `Sonar` and `load_field_guide`. `distance_of(sub,
creature)` treats a non-number from `distance_to` as very far away, and
`Game.sonar_range` falls back to the plain reach if `range_m` returns a non-number, so
an unfinished method shows a quiet HUD instead of a traceback. An unfinished
`__init__` (no `kind`/`x` attribute) still raises a normal AttributeError in the
student's own class, which names the missing attribute.

`check.py` (25 checks, solution 25/25, stub 0/25): `species_for` is swapped for the
reference table (and, in one check, for a stand-in that returns "TEST") so a Checkpoint 9
bug does not fail the `Creature` checks and so `kind` is proven to come from the
function. `draw` is checked by replacing `engine.draw_creature` with a recorder that
has the same signature, so positional or keyword calls both work. A 21-mutant run
(hardcoded or swapped-argument kind, distance without depth or sqrt, `update`
returning instead of mutating or ignoring seconds or moving depth, `__str__` without
rounding, wrong facing, kind left out of the draw call, swapped screen axes, still time
never resetting, x-only movement, `>` for `<`, no cap, ignoring power, counting the
first call, bonus added instead of multiplied, one-sided or tuple or unclamped spawns)
lost points on every mutant. Headless real-loop runs showed distinct looks, banners,
the sonar range growing 119 to 172 m over six still seconds, and the stub running
without a crash (no creatures spawn from the stub).


### Inheritance (`Jellyfish`, `Anglerfish`, `Leviathan`, `make_creature`) - cp11's design

cp11 is a deliberately lighter addendum, due with cp10: about 30 lines of student code against cp10's 45. Chapter 11 mapping: 11.1 is the superclass/subclass story and `super()`, 11.2 is polymorphism (the provided `Game` loops call `update` and `draw` on a mixed list) and `isinstance` (the provided `nearest_hunter`). Each subclass shows one different move: `Jellyfish` extends a parent method and adds attributes (`super().__init__`, then `super().update` then its own code), `Anglerfish` extends `draw` only, `Leviathan` takes an extra constructor argument, adds a helper method, and chooses between its own behavior and the parent's. No class attributes, no abstract bases, no multiple inheritance, no `__str__` override (the Leviathan inherits it on purpose, as the "nothing to write" example).

Structure: a subclass can only be defined after its parent, so cp11's `main.py` carries cp10's `Creature` and `Sonar` as reference versions ABOVE the YOUR CODE block (a `# region Checkpoint 10 (carried over)`), unlike earlier checkpoints, whose carried sections are below. Students paste their own over them. `spawn_creatures` lives inside the YOUR CODE block as a working given version with one line to change (build with `make_creature` instead of `Creature`), and the `make_creature` stub already returns a plain `Creature`, so the game keeps working at every stage. `make_creature(x, depth, speed, sub)` mirrors the `Leviathan` constructor order, and `species_for` picks the class (an if/elif ladder, the same shape as earlier alert code).

Behavior, with the constants in `main.py`:
- Jellyfish bobs: `depth = anchor_depth + JELLY_BOB_M * math.sin(age * JELLY_BOB_RATE)` (6 m, 1.2 rad/s, about a 5 second bob). `math.sin` is a Chapter 5 `math` module function; the briefing names it rather than writing the line (no ready-to-paste code rule).
- Anglerfish glow: `engine.draw_glow(screen, pos, LURE_RADIUS or LURE_RADIUS_NEAR, LURE_COLOR)` at the creature's position, 70 px normally and 115 px within 60 m, color (14, 11, 4). `draw_glow` stacks six additive layers and ignores alpha, so the color has to be tiny: the first try (18/38 px, (200, 150, 60)) was an opaque orange ball, and (90, 65, 25) at 16/30 still read as a yellow ball. A wide, very dim halo reads as light spilling into the water.
- Explanations (2026-11-30 pass): the Jellyfish `update` briefing teaches `math.sin` first (a table of inputs and outputs), then gives four ordered steps and a table of depths to check against (100.0 built, then 105.6, 104.1, 97.3, 94.0 at ages 1 to 4). It stays in words, so students still write the line. `Leviathan.update`, `Anglerfish.draw` and `make_creature` also have numbered steps, and the Leviathan has a worked number check.
- Leviathan hunts the LIGHT, not the noise: `is_hunting` is `prey.light_on and distance_to(prey) <= HUNT_SIGHT_M` (250 m). Hunting sets `speed` to plus or minus `HUNT_SPEED` (9 m/s) and moves `depth` toward the sub at `HUNT_SINK` (5 m/s); losing the light restores `cruise_speed`, which is why the extra attribute exists. The sub can outrun it (15 m/s sideways, 24 m/s up).
- Provided effects: `nearest_hunter` (uses `isinstance(creature, Leviathan)`) drives a red edge vignette that grows as it closes, a `SOMETHING IS HUNTING YOUR LIGHT. PRESS F.` line, and an `UNKNOWN` radio alert (`I SEE YOUR LIGHT.`). Nothing bites: the Leviathan is atmosphere, not damage. Turning the light off hides you but also blinds you, so the cp10 sonar and `TRACKING` line are how you follow it in the dark.

The Leviathan only appears below 1200 m, where the hull loses (depth - 1000) * 0.02 percent per second (4 percent per second at 1200 m), so students see it on a short heavy-ballast dive (100 kg dives at about 38 m/s). That is the "reward for going deep" and the hook for the parked upgrade shop (hull rating, oxygen, light, sonar paid with guide points) and a biting Leviathan as final-project ideas.

`check.py` (20 checks, solution 20/20, stub 0/20): `species_for` is swapped for the reference table (as in cp10) so a cp09 bug does not fail the subclass checks. `draw` is checked by replacing `engine.draw_creature` and `engine.draw_glow` with recorders. A 25-mutant run (no `super().update`, cosine, no amplitude, age never grows, depth drifting instead of anchored, wrong anchor, no `super().draw`, always small or inverted glow, glow in the wrong place, light or range ignored, no cruise reset, always right, depth chase reversed or missing, no cruise attribute, no prey, `make_creature` giving the Leviathan no sub or swapping classes or building one class for everything or missing the Leviathan, `spawn_creatures` still building plain `Creature` objects or one-sided) lost points on every mutant. Headless real-loop runs showed jellies bobbing, anglers spawning and glowing, a Leviathan hunting a lit sub at depth and losing it when the light went out, and the stub running without a crash (every creature stays a plain `Creature`).

Checkpoint 11's Canvas spec says `Module 11 - Inheritance`; check that against the real module name before pushing, because `match_existing` makes a duplicate module on a mismatch.

### Sonar - what it's for, and where it's going

cp04's sonar sweep isn't meant to stay decoration. The design intent is a
two-tier detection model once creatures exist:

- **Light** = short range (`155` px), full detail - if something's in it, you
  can see exactly what it is. Costs battery continuously while on.
- **Sonar** = long range (`480` px, cp04's `SONAR_RANGE_MAX`), coarse
  awareness only - tells you *something's* out there and roughly how far, not
  what it is. Also battery-scaled (`sonar_range = power * (SONAR_RANGE_MAX/100)`).

That split is the actual point: it gives a reason to approach a sonar contact
cautiously (worth the battery to light it up and look?) instead of only ever
reacting to what's already lit.

**Module 7 (Lists) - built in cp07:** `sonar_contacts` loops over the
`creatures` list, keeps the ones within the battery-scaled sonar range, and
returns their distances sorted nearest first; `frame()` shows the count and the
nearest one as a CONTACTS line. Creatures themselves are only visible inside
the light, so sonar says something is out there and the light is what
identifies it. Per-ring blips are still open if we want them later.

**Later, if still worth it when we get there:**
- Module 9 (Dicts): differentiate blips by creature type via a lookup, without
  fully identifying them - sonar tells you enough to decide, not everything.
- Module 10/11 (Classes/Inheritance): each `Creature` subclass overrides how it
  reads on sonar (a Leviathan pings very differently than plankton).

Net effect by midterm: sonar says something's near -> decide whether it's
worth the battery to close in and light it up -> once lit, scan/catalog it
(Module 9's dict + discovered-species set). Built entirely from concepts the
syllabus already covers, in order.

### cp04 revision: max_safe_depth deleted, countdown_to_dive added, sonar physics fixed

Four review passes after the first cp04 draft, based on direct feedback:

- **`max_safe_depth` and its `POWER RANGE` HUD readout are gone entirely -
  not just demoted to provided code.** It was first cut as a student `while`
  loop for being a fake loop (`start_power * METERS_PER_PERCENT` is one
  multiplication, no repetition needed) and kept as provided code for one
  revision - but a further question ("what's the actual relationship
  between battery and depth here?") exposed that there isn't one: battery
  in this sim only drains while the light is on (`_update_systems` in
  `engine.py`), never from depth. The readout wasn't an arbitrary constant
  standing in for something real, it was describing a mechanic that flatly
  doesn't exist. Provided-but-fictional was worse than not having it, so it
  was deleted outright, HUD line included.
- **`countdown_to_dive(seconds)` fills the vacated fourth-function slot**: a
  `while` loop with an `if`/`else` inside it (Module 3 review layered into
  Module 4), printing a `T-minus ...` launch sequence and beeping through two
  new `engine.py` helpers, `play_tone(freq_hz, ms)` and `wait(seconds)`.
  `play_tone` synthesizes a square/sine buffer on the fly with the stdlib
  `array` module (no sound asset files, no new dependency) and plays it via
  `pygame.mixer`; both are no-ops under `LUMEN_HEADLESS=1` and get
  lambda-mocked in `check.py` the same way `draw_ring`/`draw_tick` already
  are, so grading never actually waits or makes noise.
- **Sonar pacing**: `SWEEP_SECONDS` went 2.5 -> 8.0 -> 16.0 and
  `SONAR_RANGE_MAX` 400 -> 480 across two rounds of "too fast/flashy, and it
  should outrange the light more" feedback. At the current values a pulse
  resets once every 4 seconds (`SWEEP_SECONDS / PULSE_COUNT`) instead of
  every 0.625s originally.
- **Sonar physics fix - speed decoupled from battery.** The original formula
  was `radius = fraction * sonar_range`, where `fraction` cycles 0->1 on a
  fixed `SWEEP_SECONDS` clock regardless of battery. That means a pulse
  covers less distance in the same time as `sonar_range` shrinks - i.e. it
  visibly slows down as the battery drains, which was flagged as physically
  wrong (a sonar ping doesn't travel slower because your receiver is
  weaker). Fix: compute the pulse's true position at constant speed
  (`radius = fraction * SONAR_RANGE_MAX`, never scaled by battery), then
  only draw it `if radius <= sonar_range` - low battery now means pulses
  vanish from view partway out instead of crawling. This directly touched
  the student-facing docstring (added as its step 5) even though the
  instructor had just hand-edited that docstring's steps 1-3 and asked that
  it not be changed again - resolved by asking first rather than overwriting
  silently, since the two instructions were in direct conflict. `check.py`'s
  sonar test now expects a *subset* of the 4 pulses per frame (only the ones
  currently within `sonar_range`), not always all 4.

### Ownership migration - retired (see below for why)

The original plan here was: by the end of the course, students should feel
like they wrote the whole game, including chunks of `engine.py` itself, by
**opening `engine.py` up for direct editing once a checkpoint had the
background to do so** - a fenced YOUR CODE region inside the engine file,
same convention as `main.py`, just relocated.

**That plan is retired.** The reasoning that killed it: `main.py`'s
carry-forward pattern only works as an exercise because each week's new
code is genuinely new - there's no working version of this week's function
sitting anywhere for a student to peek at before they write it. `engine.py`,
by contrast, has been fully working and fully visible since Module 2. Asking
a student to "write" a function that's already sitting there, complete, in
a file they already have open, isn't an exercise - it's transcription. This
is a different, deeper problem than the max_safe_depth/alert_color mistake
(those were real logic, just unnecessarily split out); this is "the
assignment has no puzzle in it at all," no matter how the region is fenced
or how sparse the surrounding hints are.

The distinction that survives: reproducing existing engine internals (the
`Submarine` class, `world_y_to_screen`, anything already running) has this
problem. Writing genuinely new content that doesn't exist anywhere yet -
the `Creature` class(es) at Module 10/11, once creatures exist - does not,
since there's nothing finished to copy. Whether that new content physically
lives in `engine.py` or `main.py` is just a file-organization choice at that
point, not a different kind of ownership.

Softer alternative, not a graded exercise: nudge students to *read* through
`engine.py` once they have the background to follow it (e.g. a one-line
suggestion in a later briefing - "this is a good week to go read the
Submarine class now that you know what a class is"), rather than asking them
to reproduce it. Understanding beats rewriting-what-already-works here.

Historical roadmap (superseded by the above, kept for context on what was
tried and why it changed):

- **Module 5 (Functions):** done as planned - `frame()`'s contents split into
  named functions in `main.py`. Didn't touch `engine.py`; the actual
  instructor prompted directly for that at the time and it was talked back
  down to this for two reasons - `frame()`'s decomposition is a purer Module 5
  lesson on its own, and `tools/sync_engine.py`'s one-canonical-file model
  still isn't carry-forward-aware, so Module 10 remains the right place to
  pay that cost.

  First draft had four functions (`current_alert`, `alert_color`,
  `handle_controls`, `draw_dashboard`) with pre-written `def` lines, like
  every prior checkpoint. Instructor review cut it to two, on two separate
  grounds:
  - **`current_alert` and `alert_color` were both manufactured splits**, the
    same mistake as cp04's original `max_safe_depth` - called from exactly
    one place each, no duplication avoided. `frame()`'s only two genuine
    seams are drawing vs. input handling, so that's what got kept:
    `draw_dashboard(screen, sub, alert)` and `handle_controls(sub)`, both
    void. The 3-line hull/oxygen/alert computation stays inline in the
    *provided* `frame()` - it doesn't need to be a separate function just
    because `frame()` used to be messy; `frame()` not being "your code"
    means it doesn't have to be minimal, only correct.
  - **The `def` lines were removed entirely.** The instructor's original
    framing for this checkpoint was explicitly "students write the headers
    themselves" - giving a pre-written `def name(params):` line (as every
    checkpoint before this one does) undercuts that regardless of how sparse
    the rest of the scaffolding is. The YOUR CODE section is now a comment
    specifying the two required names/signatures in prose, with no code at
    all - `python main.py` genuinely raises `NameError` until both exist.
    That's a real, deliberate regression from the "the game always runs,
    even blank" guarantee every earlier checkpoint keeps; accepted here
    because the task is small enough (copy two groups of lines out of your
    own Checkpoint 4 `frame()`, name them, done) that the safety net matters
    less than the point of the exercise. `check.py` still fails a blank
    submission cleanly (0/13, no crash) via its existing `hasattr` checks.
- **Module 7 (Lists) / Module 9 (Dicts):** build the creature list and the
  catalog dict as student-owned from the start (in `main.py`, since that's new
  content, not a migration) rather than engine-managed state a checkpoint
  merely reads.
- ~~**Module 10 (Classes):** the first real `engine.py` hand-off candidate -
  open up the `Submarine` class (and `Creature`) for students to author
  directly in the engine file... "I wrote the submarine" becomes literally
  true.~~ **Retired** - the `Submarine` class already runs and is already
  visible; asking students to rewrite it is the transcription problem above.
  `Creature` (Module 10/11) is a different case - see below.
- ~~**Module 11 (Inheritance):** creature subclasses, likely also written
  directly into (or alongside) the engine's class hierarchy.~~ **Still
  possibly true, but not as a "hand-off"** - if `Creature` subclasses get
  written directly in `engine.py` rather than `main.py`, that's just a file
  placement choice once creatures exist, not engine ownership migrating.
- ~~**Final project:** by this point as much of `engine.py` as is reasonable
  should have passed through student hands...~~ **Retired.** The goal now is
  that students have written substantial, real code all semester (which
  `main.py` alone already delivers) - not that they've specifically touched
  the file named `engine.py`.

The `tools/sync_engine.py` infrastructure concern this used to raise (a
carry-forward-aware engine sync, once `engine.py` is partly student-edited)
is moot - `engine.py` stays fully instructor-owned and identical across
every checkpoint, same as `check.py` always has been. No sync rework needed.

---

## The two projects (midterm and final)

Both projects work the same way. Students add a feature of their own to the game and record a screen-recorded video that explains all of their code. The video is the integrity mechanism, and neither project is autograded. The midterm project is practice for the final: smaller feature, shorter video, Modules 1 to 7 only. Rules changed after Fall 2026 (202630), when the final's requirements turned out to be too loose: students scraped by with the minimum video, some features were only a pre-dive screen, and "course ideas" was unclear.

| | Midterm project | Final project |
|---|---|---|
| Folder | `checkpoints/midterm_project/` | `checkpoints/final_project/` |
| Starter `main.py` | the game after cp07 (reference versions of cp02 to cp07), no `Game` class, no radio | the game after cp11 (everything), `Game` class, radio, species, classes |
| Calibration example | `solution/midterm_project_example_main.py` (Oxygen Bubbles with tuples, 43 lines) | `solution/final_project_example_main.py` (Oxygen Bubbles with a `Bubble` class and a `GoldenBubble` subclass, 63 lines) |
| Minimum new or changed code | about 35 lines | about 60 lines |
| Major ideas (two different, each a real part of the feature) | functions with parameters and return values, a list or tuple that changes, a file, exceptions | a class, inheritance, a changing list or tuple, a dictionary or set, a file, string work, functions with parameters and return values |
| Minimum video | 7 minutes (intro 30 s, demo 1 min, walkthrough 3 min, live change 1 min, problem 1 min, next 30 s) | 10 minutes (intro 30 s, demo 1:30, walkthrough 5 min, live change 1:30, problem 1 min, next 30 s) |
| Students may edit | `main.py`, `engine.py` | `main.py`, `engine.py`, `radio.py` |
| Canvas | `Canvas Specs/midterm_project_canvas_spec.json` and `manual_paste/` | `Canvas Specs/final_project_canvas_spec.json` and `manual_paste/` |
| Timing | after cp07, with a buffer class period (you plan this in the calendar) | the last two weeks |

**Rubric (100, both projects).** Significant and noticeable 25, it works 15, course ideas 10, video code explanation 30, video live change and problem 15, video delivery 5. You set the overall weight in the gradebook.

**The rules (the briefings and Canvas text say these, and they are the standard you grade against):**
- **It runs in the dive and changes how the game plays.** A menu, question, or screen before the dive, a report after it, a separate window or popup (tkinter popups froze the game in 202630), a mini game outside the dive, a purely cosmetic change, or retuned numbers do not count as the feature. A pre-dive question or end-of-dive report is fine as an extra.
- **Line minimum.** Lines the student wrote or changed, not counting blank lines, comments, docstrings, or unchanged copies. Do not accept padding or several statements squeezed onto one line.
- **Two different major ideas**, each one a real part of the feature (delete it and the feature changes). Loops, `if`, arithmetic, `input()`, and `print()` never count. The student must say which two in the video.
- **The video explains every line they wrote or changed.** Unexplained code earns no video credit. Per-part times are minimums.
- AI tools are banned for writing or suggesting code. Collaboration with classmates is welcome and encouraged, but the project is solo and copying code is not allowed. The book, lectures, checkpoints, and internet searches are fine for looking things up, but no pasting code from online. Anything that helped with a specific part must be mentioned in the video.
- No follow-up questions. The video has to stand on its own, and an unconvincing video loses points however well the game works.
- Students do not need to run their idea by you (the briefings only say they may email a two-sentence description for the final, and not at all for the midterm). Ideas are not assigned.
- Submission is `main.py` (plus `engine.py` and `radio.py` if changed) and the video file, or the video link in the submission comment box. Allowed extensions: `py mp4 mov m4v webm mkv avi wmv`.
- Extra credit is your judgment, for projects that go well beyond the requirements and are clearly the student's own and well explained.

**check.py is not a grade.** It is a crash finder. It plays the real game loop headless for about 1,200 frames at 50, 450, 900, and 1,350 m, light on and off, drifting both ways, pressing every key in `engine._KEYMAP` (so keys a student adds are covered) every 10 frames, and reports the first crash with its file and line. It prints no score, and its output says that passing earns nothing. `tools/grade.py` does not apply to either project (no score line, and it would replace a student's edited `engine.py` with the canonical one).

**Students may edit anything**, including `engine.py`. Tuning is welcome and often needed (below about 1,000 m the hull takes `(depth - 1000) * 0.02` percent per second, so a sub dies in 15 to 25 seconds at the Leviathan's depth, which makes Leviathan features hard until the student raises `sub.rated_depth` or lowers the damage rate in `engine.py`). Tuning alone is not the feature. A student who adds a key to `engine._KEYMAP` must submit `engine.py`, or the key will not work when you run the game.

**Grading workflow.**
1. See what the student changed: `git diff --no-index --stat checkpoints/<project>/main.py <their main.py>` for the size, then the same without `--stat` for the content. Do the same for `engine.py` (and `radio.py` for the final) if they submitted them. The Grading Pipeline script `py_final_check.py` was written for the final. For the midterm it needs `checkpoints/midterm_project` as the starter and cp07 as the baseline, so adapt it before grading.
2. Run their game: put their `main.py` (and `engine.py` and `radio.py`, theirs if submitted, the originals if not) in one folder and run `python main.py`. Run `python check.py` there if you want to see whether it crashes.
3. Count their lines against the minimum, and check the feature against the rules above (does it run in the dive, does it change play, are there two real major ideas).
4. Watch the video against the rubric. Check that every changed line was explained. The live change is the best single test: ask whether the student predicted the result before running it, and whether the change altered behavior and not just a word or color.
5. Because there are no follow-up questions, the video is the whole evidence. Score it using the questions below.

**What a strong video answers (use these to judge, since you will not be asking them):**
- Walk me through what happens on the frame where the player presses the key for your feature.
- What would the player see if you set the main number (a cooldown, a cost, a radius) to 0? To a huge value?
- Why did you keep this where you did and not in a global variable or inside `frame()`?
- What happens in your function when the list is empty? When there is only one item?
- Which existing function calls your code, and where?
- If I wanted to change X (pick something near their feature), which line would you edit?

**Red flags in a video:** reading a script word for word, saying "it just does this" for a line, failing to predict the live change, naming the wrong function when asked what `frame()` calls, skipping the short lines, and code far beyond the course (comprehensions with nested conditions, lambdas, decorators, `dataclass`, techniques never taught). In 202630 the final project showed a large gap between project scores and exam performance, so treat a polished feature with a weak explanation as the main warning sign.

**Gotchas.** World-layer drawing (`draw_glow`, `draw_text`, `draw_creature`) is hidden by the darkness outside the light cone, while `draw_hud_text` is always visible. The briefing explains this in "the toolbox", and it is the most likely "my feature is invisible" question. Keys the game knows are `W A S D F L E SPACE TAB UP DOWN LEFT RIGHT`; `W A S D` and `F` are used, and a student who wants another key adds it to `engine._KEYMAP` and submits `engine.py`. The midterm starter has no banner helper and no radio (both arrive in later checkpoints), so midterm features show messages with `engine.draw_hud_text` and a timer from `engine.now()`.

## Controls (changed after 202630)

The controls were arrows plus `L` in Fall 2026. They are now `S` dive, `W` rise, `A` and `D` drift, `F` light, and `Esc` to quit. The engine key table still includes the arrows and `L`, so they are free for student features. Engine version is 1.3. Every checkpoint's `main.py`, `briefing.md`, the cp05 check, the Canvas text, and the solutions were updated. The Canvas course for 202710 still has the old controls until the descriptions and files are replaced (see `Canvas Specs/manual_paste/UPLOAD_CHECKLIST.md`).

## Status of this repo

- [x] `engine.py` v1.0 - window, loop, keyboard, ocean/darkness rendering, sub systems sim, HUD (pilot / target-depth line / ballast->dive-rate / power), dive-plan I/O, `draw_tick` (optional color arg from cp04 on), `draw_ring`, `draw_hud_text` (dashboard layer composited on top of the darkness so status readouts never get dimmed - see below), `play_tone`/`wait` (synthesized beeps + pause, from cp04 on - no-ops under `LUMEN_HEADLESS`)
- [x] `cp02_io`, `cp03_decisions`, `cp04_loops`, `cp05_functions`, `cp06_files`, `cp07_lists`, `cp08_strings`, `cp09_dicts` - complete (main + briefing + check + reference solution). cp08 and cp09 are built locally and not yet pushed to Canvas or GitHub
- [x] `cp10_classes` - finalized 2026-11-30 (main + briefing + check + solution + `cp10_canvas_spec.json`), pushed to GitHub; Canvas is manual (no API token), paste-ready HTML in `Canvas Specs/manual_paste/`
- [x] `cp11_inheritance` - finalized 2026-11-30 (main + briefing + check + solution + `cp11_canvas_spec.json`), pushed to GitHub; Canvas is manual, paste-ready HTML in `Canvas Specs/manual_paste/`; `cp12` (recursion) is dropped, the final project takes its place
- [ ] `solution/lumen_full.py` - the finished game for playtesting - not built yet
- [ ] `tools/build_zips.py` - one-command per-checkpoint zip builder - not built yet
- [x] `final_project` - built 2026-12-01, requirements tightened 2026-12-14 (60 line minimum, runs in the dive, defined major ideas, 10 minute video that explains every line); see "The two projects"
- [x] `midterm_project` - built 2026-12-14 (starter is the game after cp07, 35 line minimum, 7 minute video, `solution/midterm_project_example_main.py`, Canvas spec and paste-ready HTML); not on Canvas yet
- [x] Controls changed to WASD and F, engine 1.3, text cleanup of every checkpoint ("this week" became "this checkpoint", dashes removed), Canvas descriptions for cp02 to cp11 regenerated in `Canvas Specs/manual_paste/` with upload folders and a checklist
