"""
Checkpoint 10 auto-check.   Run:  python check.py

Imports the Creature class, the Sonar class, and spawn_creatures from main.py
and exercises them directly. No window opens. Paste the final score into Canvas.
"""

import os

os.environ["LUMEN_HEADLESS"] = "1"

TOTAL_CHECKS = 25

results = []

# The species table from Checkpoint 9, written out independently of main.py:
# (code, depth low, depth high, speed low, speed high)
SPECIES = [("JLY", 0, 250, 0, 2), ("SQD", 0, 400, 2, 100), ("ANG", 250, 700, 0, 2),
           ("VIP", 400, 900, 2, 100), ("GUL", 700, 1200, 0, 2), ("FNG", 900, 1200, 2, 100),
           ("LEV", 1200, 10000, 0, 2), ("PHT", 1200, 10000, 2, 100)]


def check(label, passed, detail=""):
    results.append(bool(passed))
    flag = "[PASS]" if passed else "[FAIL]"
    print(f"  {flag} {label}" + ("" if passed or not detail else f"   ({detail})"))


def attempt(label, test):
    """Run one check. test() returns (passed, detail); a crash counts as a fail."""
    try:
        passed, detail = test()
    except Exception as exc:
        check(label, False, repr(exc))
    else:
        check(label, passed, detail)


def ref_species(depth, speed):
    for code, low, high, slow, fast in SPECIES:
        if low <= depth < high and slow <= abs(speed) < fast:
            return code
    return ""


def close(a, b, tol=1e-6):
    return isinstance(a, (int, float)) and abs(a - b) <= tol


def main():
    try:
        import main as student
    except Exception as exc:
        print(f"  [FAIL] could not import main.py: {exc!r}")
        return _report(0, TOTAL_CHECKS)

    for name in ("Creature", "Sonar", "spawn_creatures", "species_for"):
        if not hasattr(student, name):
            print(f"  [FAIL] main.py has no {name}")
            return _report(0, TOTAL_CHECKS)

    import engine

    Creature = student.Creature
    Sonar = student.Sonar
    still_move = getattr(student, "STILL_MOVE_M", 0.01)
    quiet_seconds = getattr(student, "QUIET_SECONDS", 6.0)
    quiet_bonus = getattr(student, "QUIET_BONUS", 0.5)

    def make_sub(x=0.0, depth=0.0, power=100.0):
        sub = engine.Submarine(engine.DEFAULT_DIVEPLAN)
        sub.x = x
        sub.depth = depth
        sub.power = power
        return sub

    def with_species(test, fn=ref_species):
        """Run a test with species_for swapped for a known-good one (or a stand-in), so a
        bug in Checkpoint 9 doesn't also fail the Creature checks."""
        old = student.species_for
        student.species_for = fn
        try:
            return test()
        finally:
            student.species_for = old

    # --- Creature: __init__ ------------------------------------------------------
    def t_init_attrs():
        c = Creature(10.0, 200.0, 3.0)
        got = (c.x, c.depth, c.speed)
        return got == (10.0, 200.0, 3.0), f"expected (10.0, 200.0, 3.0) for x, depth, speed, got {got!r}"
    attempt("Creature stores x, depth, and speed as attributes", lambda: with_species(t_init_attrs))

    def t_init_kind():
        pairs = [((10.0, 200.0, 3.0), "SQD"), ((0.0, 500.0, -1.0), "ANG"), ((0.0, 1500.0, 5.0), "PHT")]
        got = [(args, Creature(*args).kind) for args, _ in pairs]
        bad = [(a, g, e) for (a, g), (_, e) in zip(got, pairs) if g != e]
        return not bad, f"(args, got, expected) mismatches: {bad[:2]!r}"
    attempt("Creature sets kind to the species code ('SQD' at 200 m moving 3.0)",
            lambda: with_species(t_init_kind))

    def t_init_kind_calls():
        c = with_species(lambda: Creature(1.0, 2.0, 3.0), fn=lambda depth, speed: "TEST")
        return c.kind == "TEST", f"kind should come from species_for(depth, speed), got {c.kind!r}"
    attempt("Creature gets its kind by calling species_for(depth, speed)", t_init_kind_calls)

    # --- Creature: distance_to -----------------------------------------------------
    def t_distance_basic():
        sub = make_sub(x=10.0, depth=100.0)
        got = Creature(13.0, 104.0, 0.0).distance_to(sub)
        return close(got, 5.0), f"a creature 3 m over and 4 m down is 5.0 m away, got {got!r}"
    attempt("Creature.distance_to measures the straight-line distance to the sub",
            lambda: with_species(t_distance_basic))

    def t_distance_depth():
        sub = make_sub(x=0.0, depth=100.0)
        c = Creature(0.0, 400.0, 1.0)
        far = c.distance_to(sub)
        left = Creature(-30.0, 100.0, -1.0).distance_to(sub)
        ok = close(far, 300.0) and close(left, 30.0) and (c.x, c.depth, c.speed) == (0.0, 400.0, 1.0)
        return ok, f"expected 300.0 and 30.0 (and an unchanged creature), got {far!r} and {left!r}"
    attempt("Creature.distance_to counts depth, works on either side, and changes nothing",
            lambda: with_species(t_distance_depth))

    # --- Creature: update ------------------------------------------------------------
    def t_update_right():
        c = Creature(10.0, 200.0, 3.0)
        result = c.update(2.0)
        ok = close(c.x, 16.0) and c.depth == 200.0 and c.speed == 3.0 and result is None
        return ok, f"expected x 16.0 with depth and speed unchanged and nothing returned, got x {c.x!r}, result {result!r}"
    attempt("Creature.update moves the creature by speed times seconds", lambda: with_species(t_update_right))

    def t_update_left():
        c = Creature(0.0, 100.0, -2.5)
        c.update(0.5)
        c.update(0.5)
        return close(c.x, -2.5), f"two half-second updates at -2.5 m/s should reach x -2.5, got {c.x!r}"
    attempt("Creature.update works for a creature swimming left, and adds up over several calls",
            lambda: with_species(t_update_left))

    def t_independent():
        a = Creature(0.0, 100.0, 4.0)
        b = Creature(50.0, 300.0, -1.0)
        a.update(1.0)
        ok = close(a.x, 4.0) and close(b.x, 50.0) and a is not b
        a2 = [Creature(0.0, 10.0, 1.0), Creature(0.0, 10.0, 2.0)]
        for c in a2:
            c.update(1.0)
        ok = ok and close(a2[0].x, 1.0) and close(a2[1].x, 2.0)
        return ok, f"each creature should keep its own x; got {a.x!r}, {b.x!r}, {a2[0].x!r}, {a2[1].x!r}"
    attempt("Each Creature keeps its own values (updating one leaves the others alone)",
            lambda: with_species(t_independent))

    # --- Creature: __str__ -------------------------------------------------------------
    def t_str():
        got = [str(Creature(10.0, 200.0, 3.0)), str(Creature(5.0, 400.0, -0.5))]
        expected = ["SQD at 200 m, 3.0 m/s", "ANG at 400 m, -0.5 m/s"]
        return got == expected, f"expected {expected!r}, got {got!r}"
    attempt("str(creature) gives text like 'SQD at 200 m, 3.0 m/s'", lambda: with_species(t_str))

    def t_str_round():
        got = str(Creature(0.0, 199.6, 2.96))
        return got == "SQD at 200 m, 3.0 m/s", f"199.6 m and 2.96 m/s should read 'SQD at 200 m, 3.0 m/s', got {got!r}"
    attempt("str(creature) rounds the depth to a whole number and the speed to one decimal",
            lambda: with_species(t_str_round))

    # --- Creature: draw ------------------------------------------------------------------
    def drawn(creature, sub):
        calls = []

        def fake(surface, pos, facing=1, kind=""):
            calls.append((surface, pos, facing, kind))
        old = engine.draw_creature
        engine.draw_creature = fake
        try:
            creature.draw("SCREEN", sub)
        finally:
            engine.draw_creature = old
        return calls

    def t_draw_pos():
        sub = make_sub(x=0.0, depth=100.0)
        calls = drawn(Creature(10.0, 120.0, 3.0), sub)
        expected = ("SCREEN", (engine.world_x_to_screen(sub, 10.0), engine.world_y_to_screen(sub, 120.0)), 1, "SQD")
        return calls == [expected], f"expected one call {expected!r}, got {calls!r}"
    attempt("Creature.draw calls engine.draw_creature with its screen position and its kind",
            lambda: with_species(t_draw_pos))

    def t_draw_right():
        sub = make_sub(x=0.0, depth=100.0)
        got = [drawn(Creature(10.0, 120.0, s), sub) for s in (3.0, 0.0, 0.5)]
        facings = [c[0][2] if len(c) == 1 else None for c in got]
        return facings == [1, 1, 1], f"speeds 3.0, 0.0, 0.5 should all face right (1), got {facings!r}"
    attempt("Creature.draw faces right when the speed is 0 or more", lambda: with_species(t_draw_right))

    def t_draw_left():
        sub = make_sub(x=0.0, depth=100.0)
        got = [drawn(Creature(10.0, 120.0, s), sub) for s in (-0.1, -3.0)]
        facings = [c[0][2] if len(c) == 1 else None for c in got]
        return facings == [-1, -1], f"negative speeds should face left (-1), got {facings!r}"
    attempt("Creature.draw faces left when the speed is negative", lambda: with_species(t_draw_left))

    # --- Sonar ---------------------------------------------------------------------------
    def t_sonar_init():
        s = Sonar(120.0)
        got = (s.base_range_m, s.still_seconds, s.last_x, s.last_depth)
        return got == (120.0, 0.0, None, None), \
            f"expected base_range_m 120.0, still_seconds 0.0, last_x None, last_depth None; got {got!r}"
    attempt("Sonar starts with its base range, no still time, and no last position", t_sonar_init)

    def t_sonar_rest():
        s = Sonar(120.0)
        got = [s.range_m(100), s.range_m(50), s.range_m(0)]
        ok = close(got[0], 120.0) and close(got[1], 60.0) and close(got[2], 0.0)
        return ok, f"with no still time expected [120.0, 60.0, 0.0] at power 100, 50, 0; got {got!r}"
    attempt("Sonar.range_m is the base range scaled by battery power", t_sonar_rest)

    def t_sonar_first():
        s = Sonar(120.0)
        sub = make_sub(x=40.0, depth=250.0)
        s.update(sub, 1.0)
        ok = close(s.still_seconds, 0.0) and s.last_x == 40.0 and s.last_depth == 250.0
        return ok, f"first update should add nothing and remember (40.0, 250.0), got {s.still_seconds!r}, {s.last_x!r}, {s.last_depth!r}"
    attempt("Sonar.update remembers the sub's position and adds nothing on the first call", t_sonar_first)

    def t_sonar_still():
        s = Sonar(120.0)
        sub = make_sub(x=40.0, depth=250.0)
        for i in range(4):
            s.update(sub, 1.0)
        ok = close(s.still_seconds, 3.0) and close(s.range_m(100), 120.0 * (1 + quiet_bonus * 3.0 / quiet_seconds))
        return ok, f"after the first call and 3 more still seconds expected still_seconds 3.0 and range 150.0, got {s.still_seconds!r} and {s.range_m(100)!r}"
    attempt("Sonar counts still seconds, and the range grows with them (3 s still gives 150 m)", t_sonar_still)

    def t_sonar_reset():
        s = Sonar(120.0)
        sub = make_sub(x=0.0, depth=100.0)
        for i in range(5):
            s.update(sub, 1.0)
        sub.x = 1.0
        s.update(sub, 1.0)
        reset = close(s.still_seconds, 0.0) and s.last_x == 1.0
        s.update(sub, 1.0)
        ok = reset and close(s.still_seconds, 1.0)
        return ok, f"moving 1 m should reset still_seconds to 0.0 and remember the new x, then still time builds again; got {s.still_seconds!r}, last_x {s.last_x!r}"
    attempt("Sonar.update resets the still time when the sub moves sideways, and remembers the new spot", t_sonar_reset)

    def t_sonar_depth():
        s = Sonar(120.0)
        sub = make_sub(x=0.0, depth=100.0)
        for i in range(4):
            s.update(sub, 1.0)
        sub.depth = 100.5
        s.update(sub, 1.0)
        return close(s.still_seconds, 0.0) and s.last_depth == 100.5, \
            f"a sub that changed depth by 0.5 m is not still; got still_seconds {s.still_seconds!r}, last_depth {s.last_depth!r}"
    attempt("Sonar.update treats a change in depth as moving too", t_sonar_depth)

    def t_sonar_tiny():
        s = Sonar(120.0)
        sub = make_sub(x=0.0, depth=100.0)
        s.update(sub, 1.0)
        sub.x = still_move / 10
        s.update(sub, 1.0)
        return close(s.still_seconds, 1.0), \
            f"a move of {still_move / 10} m is under STILL_MOVE_M ({still_move}), so it still counts as still; got {s.still_seconds!r}"
    attempt("Sonar.update counts a move smaller than STILL_MOVE_M as still", t_sonar_tiny)

    def t_sonar_cap():
        s = Sonar(120.0)
        sub = make_sub(x=0.0, depth=100.0)
        for i in range(11):
            s.update(sub, 1.0)
        got = s.range_m(100)
        return close(got, 120.0 * (1 + quiet_bonus)), f"10 still seconds should cap at 180.0, got {got!r}"
    attempt("Sonar.range_m stops growing once the sub has been still for QUIET_SECONDS (cap 180 m)", t_sonar_cap)

    def t_sonar_power_bonus():
        s = Sonar(120.0)
        sub = make_sub(x=0.0, depth=100.0)
        for i in range(8):
            s.update(sub, 1.0)
        got = s.range_m(50)
        return close(got, 90.0), f"full bonus at power 50 should be 120 * 0.5 * 1.5 = 90.0, got {got!r}"
    attempt("Sonar.range_m applies the quiet bonus and the battery power together", t_sonar_power_bonus)

    # --- spawn_creatures ---------------------------------------------------------------------
    min_dx = getattr(student, "SPAWN_MIN_DX", 130.0)
    max_dx = getattr(student, "SPAWN_MAX_DX", 240.0)
    spread = getattr(student, "SPAWN_DEPTH_SPREAD", 120.0)
    min_depth = getattr(student, "MIN_CREATURE_DEPTH", 30.0)
    max_speed = getattr(student, "MAX_CREATURE_SPEED", 6.0)

    def t_spawn_objects():
        sub = make_sub(x=0.0, depth=300.0)
        got = student.spawn_creatures(sub, 6)
        none = student.spawn_creatures(sub, 0)
        ok = (isinstance(got, list) and len(got) == 6 and all(isinstance(c, Creature) for c in got)
              and none == [])
        return ok, f"expected a list of 6 Creature objects (and [] for 0), got {got!r}"
    attempt("spawn_creatures returns a list of Creature objects, one per count",
            lambda: with_species(t_spawn_objects))

    def t_spawn_sides():
        sub = make_sub(x=500.0, depth=300.0)
        crowd = student.spawn_creatures(sub, 300)
        dxs = [c.x - sub.x for c in crowd]
        in_range = all(min_dx <= abs(d) <= max_dx for d in dxs)
        both = any(d < 0 for d in dxs) and any(d > 0 for d in dxs)
        return in_range and both, \
            f"every creature should start {min_dx} to {max_dx} m to the left or right of the sub, and both sides should be used"
    attempt("spawn_creatures starts creatures off to the side of the sub, on either side",
            lambda: with_species(t_spawn_sides))

    def t_spawn_limits():
        sub = make_sub(x=0.0, depth=40.0)
        crowd = student.spawn_creatures(sub, 300)
        depths_ok = all(max(sub.depth - spread, min_depth) - 1e-9 <= c.depth <= sub.depth + spread + 1e-9
                        for c in crowd)
        speeds_ok = all(abs(c.speed) <= max_speed + 1e-9 for c in crowd)
        kinds_ok = all(c.kind == ref_species(c.depth, c.speed) for c in crowd)
        both = any(c.speed < 0 for c in crowd) and any(c.speed > 0 for c in crowd)
        ok = depths_ok and speeds_ok and kinds_ok and both
        return ok, (f"depths within the spread and never shallower than {min_depth} m: {depths_ok}; "
                    f"speeds within +/-{max_speed}: {speeds_ok}; kinds set: {kinds_ok}; both directions: {both}")
    attempt("spawn_creatures keeps depth and speed in range, and each creature gets its kind",
            lambda: with_species(t_spawn_limits))

    _report(sum(results), len(results))


def _report(score, total):
    points = round(score / total * 100) if total else 0
    print()
    print(f"  SCORE: {score} / {total}      POINTS: {points} / 100")
    if score == total:
        print("  All checks passed. Submit this output to Canvas.")
    else:
        print("  Some checks failed - see the [FAIL] lines above.")


if __name__ == "__main__":
    main()
