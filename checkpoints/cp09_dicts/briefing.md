# Checkpoint 9: The Field Guide

**Module 9: Dictionaries and Sets**
**Concepts:** dictionaries (looking up, adding, counting with them, nested dictionaries), sets (`add`, `in`, set math), and saving an object with `pickle`

---

## The story so far

Creatures are not all the same. In this checkpoint the sub gets a **field guide**, and one dictionary holds all of it.

`CATALOG` has one entry per species, keyed by a three-letter code like `"JLY"`. Each entry is itself a dictionary: the species' `"name"`, the `"points"` it is worth, the `"low"` and `"high"` depths where it lives, and the `"speed_low"` and `"speed_high"` speeds it moves at. A creature belongs to a species when **both** bands hold it: `low <= depth < high` and `speed_low <= abs(speed) < speed_high`.

The depth bands overlap, so one stretch of water holds more than one species. The speed tells them apart. Drifters move slower than 2 meters per second and swimmers move at 2 or faster, so a Glass Jelly and a Lantern Squid can float at the same depth and still be different species. Every creature the game spawns has a random speed, so the mix you meet changes from dive to dive.

Your scanner identifies any creature that comes within `SCAN_RANGE_M` meters. Each species you find for the first time goes into a **set** called `discovered` and earns its points, and a banner and the radio announce it. The set is saved to `field_guide.dat`, so a species you found on one dive is still found on the next.

The surface station keeps its own records, `STATION_RECORDS`, of species it already knows about. After you find something, the station compares your guide with its own: what you both have, what only you have found (**new to science**), and what the station has that you haven't seen yet. The left side of the screen shows your progress and that comparison, and a new **NEARBY** line under CONTACTS shows which species your sonar can hear right now.

The `def` lines are given again in this checkpoint, same as Checkpoints 4, 6, 7, and 8.

---

## What to do

Open `main.py`. Fill in the bodies of the seven functions between `BEGIN YOUR CODE (Checkpoint 9)` and `END YOUR CODE`. Don't change any `def` line or the constants above them, including `CATALOG` and `STATION_RECORDS`.

> `frame()` is provided. Each frame it calls your `scan_creatures`, saves the guide with your `save_field_guide` when something new turns up, and draws the progress lines with `collection_score`, `compare_guides`, and `census`. On the first frame it loads the saved set with your `load_field_guide`. You don't need to add any calls yourself.
>
> Below `frame()` is a **Checkpoint 8 (carried over)** section with reference versions of the last checkpoint's five functions, then Checkpoints 7, 6, 5, 4, 3, and 2 the same way. If you did those checkpoints, paste your own versions in over the references.

### 1. `species_for(depth, speed)`: returns a string

Returns the code of the species for a creature at this depth moving at this speed. A creature at `100` meters moving at `0.5` gives `"JLY"`, and at `100` meters moving at `3` gives `"SQD"`. Both bands include their low edge but not their high one, so a depth of `250` is not in `JLY`'s band, and a speed of exactly `2` counts as a swimmer.

A creature swimming left has a negative speed, but only how fast it moves matters. Use the magnitude of the speed.

Loop over `CATALOG` and look at each entry's values. Return the code (the key), not the entry.

### 2. `census(creatures)`: returns a dictionary

Counts the creatures by species. Returns a dictionary that maps each species code to how many creatures of that species are in the list, like `{"JLY": 2, "SQD": 1}`. Only species that appear get an entry, and an empty list gives `{}`.

A creature is `(x, depth, speed)`, and its species comes from its depth and speed, so call `species_for`.

### 3. `scan_creatures(sub, creatures, discovered)`: returns a list

Identifies every creature within `SCAN_RANGE_M` meters of the sub, using straight-line distance with depth included. Call `distance_to_creature` from Checkpoint 7.

Species that are **not** in the set `discovered` yet are new. Add them to that set, and return their codes as a list in alphabetical order. A species that shows up more than once is still returned only once. If nothing new is in range, return an empty list.

Change the set you were given. Don't build a replacement for it.

### 4. `collection_score(discovered)`: returns an int

Returns the total points of every species in the set, taken from `CATALOG`. An empty set is worth `0`.

### 5. `compare_guides(mine, station)`: returns a dictionary

Compares your guide with the station's records. Both arguments are sets of species codes. Returns a dictionary with four keys, each holding a set:

| Key | Holds |
|---|---|
| `"confirmed"` | species in both your guide and the station's |
| `"new_to_science"` | species in your guide that the station doesn't have |
| `"leads"` | species the station has that you haven't found yet |
| `"all"` | every species that is in either one |

Build each one with set math. Don't change `mine` or `station`.

### 6. `save_field_guide(discovered, path=GUIDE_PATH)`: void

Saves the set `discovered` to the file at `path`, so it survives between runs. Use the `pickle` module, which saves a whole Python object in one call. It writes bytes instead of text.

### 7. `load_field_guide(path=GUIDE_PATH)`: returns a set

Loads the set that `save_field_guide` saved at `path` and returns it. If the file doesn't exist yet, which is the case on the very first run, return an empty set.

---

## Try it

Delete any `field_guide.dat` in the folder, then run `python main.py`. The left side should read `FIELD GUIDE  0 / 8`. Dive down and drift toward a creature. When one gets within about 40 meters a banner announces the species, the surface radios in about it, and the guide fills in. Species the station has no record of are marked **NEW TO SCIENCE**, and the counts under `FIELD GUIDE` update. Dive deeper to find more, and watch `NEARBY`: the same depth can hold a different species depending on how fast a creature is moving. The deepest water is below the hull's rated depth, so it is a gamble, and something may have a comment if you find the Leviathan.

Close the game and run it again. Your `FIELD GUIDE` count should still be there, which means the file saved and loaded correctly.

---

## Done when

`python check.py` prints **29 / 29** (100 points). It checks:

- `species_for()` uses both depth and speed to pick the species, handles negative speeds, and puts values right on a band's edge in the correct band
- `census()` counts creatures per species, with entries only for species that appear
- `scan_creatures()` returns the new species in range in alphabetical order, adds them to the set you passed in, skips ones already found and ones out of range, and returns each species once
- `collection_score()` adds up the right points
- `compare_guides()` returns the four sets correctly, including for identical and empty guides, and leaves the sets you passed in alone
- `save_field_guide()` writes the set with `pickle`, and `load_field_guide()` returns it as a set, or an empty set when there is no file

Submit `main.py` to Canvas. `check.py` runs the same checks the grader uses.

---

## Hints

- A dictionary maps keys to values: `entry["points"]` looks one up. A `for` loop over a dictionary gives you its keys.
- `.items()` gives key and value together if you want both in the loop.
- `abs(x)` gives the magnitude of a number, which is its size without the sign.
- A key has to exist before you can add to its value. `in` tests whether a key is in a dictionary, and `.get(key, default)` looks one up with a fallback.
- `set()` makes an empty set. `{}` makes an empty dictionary, not a set.
- A set holds each value once. `.add(x)` puts one in, and `x in some_set` tests for it.
- Sets have math. With two sets `a` and `b`: `a & b` is what they share, `a | b` is everything in either, and `a - b` is what is in `a` but not in `b`. Each one makes a new set and leaves `a` and `b` alone.
- Sets have no order, so they can't be sorted in place. A list can sort itself with `.sort()`, as in Checkpoint 7. There is also a built-in `sorted(x)` that gives back a new sorted list from a list or a set, and `list(some_set)` turns a set into a list if you need one.
- `pickle.dump(object, file)` writes and `pickle.load(file)` reads. Open the file with `"wb"` to write bytes and `"rb"` to read them.
- A missing file raises `FileNotFoundError`, the same as in Checkpoint 6.
- A good order: `species_for`, `collection_score`, and `compare_guides` are the quickest, then `census`, then `save_field_guide` and `load_field_guide`. `scan_creatures` takes the most thought, because it finds the species, changes the set, and builds the sorted list.
- Write one function and run `python check.py` before starting the next.

## If you are stuck or joining late

The carried-over sections at the bottom of `main.py` already have working versions of Checkpoints 2 through 8, so you don't need those files. Do the `SETUP.md` setup if you haven't, then write the seven functions here. If you did the earlier checkpoints, swap your own code into those sections.
