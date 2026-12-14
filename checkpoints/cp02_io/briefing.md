# Checkpoint 2: Pre-Dive Intake

**Module 2: Input, Processing, and Output**
**Concepts:** `input()`, `print()`, variables, `int()` / `float()` conversion, arithmetic, named constants

---

## The story so far

You are the pilot of the submersible *Lumen*. Before every dive, mission control
files a **dive plan**: who is diving, how deep they are going, how much ballast
(sinking weight) they are carrying, and how charged the battery is.

In this checkpoint you write the intake form. In the next checkpoint the
submarine starts using it.

---

## What to do

Open `main.py`. Between the two lines that say `BEGIN YOUR CODE` and
`END YOUR CODE`, write the program:

| # | Step | Store in | Notes |
|---|------|----------|-------|
| 1 | Ask for the pilot's name | `pilot` | plain text, no conversion |
| 2 | Ask for target depth in meters | `target_depth` | a whole number, so use `int(input(...))` |
| 3 | Ask for ballast in kg | `ballast_kg` | a decimal is fine, so use `float(input(...))` |
| 4 | Ask for battery charge percent | `battery_pct` | a decimal is fine, so use `float(...)` |
| 5 | Compute descent time | `descent_seconds` | `target_depth / DESCENT_RATE` |
| 6 | Print the briefing | none | pilot, depth, ballast, battery, and descent time to 1 decimal |

`DESCENT_RATE` is already defined for you at the top of the file (20.0 m/s).

---

## Example run

```
========================================
        LUMEN: PRE-DIVE INTAKE
========================================
Pilot name: Marlow
Target depth (m): 450
Ballast (kg): 40
Battery (%): 100

--- DIVE PLAN ---
Pilot:          Marlow
Target depth:   450 m
Ballast:        40.0 kg
Battery:        100.0 %
Descent time:   22.5 s
```

Your wording and spacing do not have to match exactly, but the **five values must
appear** and the descent time must be **22.5** for this input.

After you close the little briefing window that pops up, you are done.

---

## Done when

`python check.py` prints **9 / 9** (100 points). It checks that:

- the program runs without crashing
- `diveplan.json` gets written
- `pilot` is saved as the text `Marlow`
- `target_depth` is saved as the **integer** `450` (not the text `"450"`)
- `ballast_kg` and `battery_pct` are saved as **floats** (`40.0`, `100.0`)
- the printed briefing contains the pilot name, the depth, and the descent time `22.5`

Submit your `main.py` to Canvas. Run `check.py` first to see your score. The
grader runs the same check on the file you turn in.

**Keep your finished `main.py`.** In the next checkpoint you will carry this
pre-dive intake forward into Checkpoint 3, so you can paste your own version in
instead of the reference one.

---

## Hints

- `int(input("Target depth (m): "))` does the asking and the converting in one line.
- To show one decimal place, use `print("Descent time:", round(descent_seconds, 1), "s")`
  or an f-string: `print(f"Descent time: {descent_seconds:.1f} s")`.
- If `check.py` says `target_depth` is text, you forgot `int(...)` on that line.
- Run `python main.py` yourself first and make sure it looks right.

## If you are stuck or joining late

You do not need any previous checkpoint to do this one. Make sure you have done
the one-time setup in `SETUP.md` (the venv), then work only in `main.py`.
