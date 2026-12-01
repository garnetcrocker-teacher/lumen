"""
Checkpoint 11 auto-check.   Run:  python check.py

Imports Jellyfish, Anglerfish, Leviathan, make_creature, and spawn_creatures
from main.py and exercises them directly. No window opens. Paste the final
score into Canvas.
"""

import math
import os

os.environ["LUMEN_HEADLESS"] = "1"

TOTAL_CHECKS = 20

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

    for name in ("Creature", "Jellyfish", "Anglerfish", "Leviathan", "make_creature",
                 "spawn_creatures", "species_for"):
        if not hasattr(student, name):
            print(f"  [FAIL] main.py has no {name}")
            return _report(0, TOTAL_CHECKS)

    import engine

    Creature = student.Creature
    Jellyfish = student.Jellyfish
    Anglerfish = student.Anglerfish
    Leviathan = student.Leviathan
    bob_m = getattr(student, "JELLY_BOB_M", 6.0)
    bob_rate = getattr(student, "JELLY_BOB_RATE", 1.2)
    lure_radius = getattr(student, "LURE_RADIUS", 70)
    lure_near_radius = getattr(student, "LURE_RADIUS_NEAR", 115)
    lure_near_m = getattr(student, "LURE_NEAR_M", 60.0)
    lure_color = getattr(student, "LURE_COLOR", (14, 11, 4))
    hunt_sight = getattr(student, "HUNT_SIGHT_M", 250.0)
    hunt_speed = getattr(student, "HUNT_SPEED", 9.0)
    hunt_sink = getattr(student, "HUNT_SINK", 5.0)

    def make_sub(x=0.0, depth=0.0, light=True):
        sub = engine.Submarine(engine.DEFAULT_DIVEPLAN)
        sub.x = x
        sub.depth = depth
        sub.light_on = light
        return sub

    def with_species(test, fn=ref_species):
        """Run a test with species_for swapped for a known-good one, so a bug in
        Checkpoint 9 doesn't also fail the checks here."""
        old = student.species_for
        student.species_for = fn
        try:
            return test()
        finally:
            student.species_for = old

    def drawn(creature, sub):
        """Run creature.draw with the engine's drawing calls replaced by recorders."""
        calls = []

        def fake_creature(surface, pos, facing=1, kind=""):
            calls.append(("creature", surface, pos, facing, kind))

        def fake_glow(surface, pos, radius, color):
            calls.append(("glow", surface, pos, radius, color))
        old_c, old_g = engine.draw_creature, engine.draw_glow
        engine.draw_creature, engine.draw_glow = fake_creature, fake_glow
        try:
            creature.draw("SCREEN", sub)
        finally:
            engine.draw_creature, engine.draw_glow = old_c, old_g
        return calls

    # --- Jellyfish -------------------------------------------------------------------
    def t_jelly_inherits():
        j = Jellyfish(10.0, 100.0, 1.5)
        ok = (issubclass(Jellyfish, Creature) and isinstance(j, Creature)
              and (j.x, j.depth, j.speed, j.kind) == (10.0, 100.0, 1.5, "JLY"))
        return ok, (f"Jellyfish should be a subclass of Creature whose __init__ still sets x, depth, speed, "
                    f"and kind (JLY); got subclass {issubclass(Jellyfish, Creature)}")
    attempt("Jellyfish is a subclass of Creature and keeps its x, depth, speed, and kind",
            lambda: with_species(t_jelly_inherits))

    def t_jelly_init():
        j = Jellyfish(10.0, 120.0, 1.5)
        return (j.anchor_depth, j.age) == (120.0, 0.0), \
            f"expected anchor_depth 120.0 and age 0.0, got {j.anchor_depth!r} and {j.age!r}"
    attempt("Jellyfish adds anchor_depth (its starting depth) and age (0.0)",
            lambda: with_species(t_jelly_init))

    def t_jelly_move():
        j = Jellyfish(10.0, 120.0, 1.5)
        result = j.update(2.0)
        j.update(0.5)
        ok = close(j.x, 13.75) and j.speed == 1.5 and close(j.age, 2.5) and result is None
        return ok, (f"a jelly at 1.5 m/s should drift sideways like any Creature (2.5 seconds gives x 13.75) and its "
                    f"age should add up to 2.5; got x {j.x!r}, age {j.age!r}")
    attempt("Jellyfish.update drifts sideways like any Creature and adds the seconds to its age",
            lambda: with_species(t_jelly_move))

    def t_jelly_bob():
        j = Jellyfish(0.0, 120.0, 0.5)
        depths = []
        for i in range(240):
            j.update(0.05)
            depths.append(j.depth)
        high = max(depths) - 120.0
        low = 120.0 - min(depths)
        within = all(abs(d - 120.0) <= bob_m + 1e-6 for d in depths)
        starts_mid = abs(depths[0] - 120.0) < bob_m * 0.5
        ok = within and starts_mid and high >= bob_m * 0.9 and low >= bob_m * 0.9
        return ok, (f"over 12 seconds the depth should swing smoothly up to {bob_m} m above and below 120.0, "
                    f"starting near the middle; got high {high:.2f}, low {low:.2f}, within limit {within}")
    attempt("Jellyfish bobs above and below its anchor depth, never more than JELLY_BOB_M",
            lambda: with_species(t_jelly_bob))

    # --- Anglerfish ------------------------------------------------------------------
    def t_angler_inherits():
        sub = make_sub(x=0.0, depth=500.0)
        a = Anglerfish(100.0, 500.0, 0.5)
        calls = [c for c in drawn(a, sub) if c[0] == "creature"]
        expected = ("creature", "SCREEN",
                    (engine.world_x_to_screen(sub, 100.0), engine.world_y_to_screen(sub, 500.0)), 1, "ANG")
        return issubclass(Anglerfish, Creature) and calls == [expected], \
            f"the angler should still be drawn once as a creature, expected {expected!r}, got {calls!r}"
    attempt("Anglerfish is a subclass of Creature and is still drawn as a creature (kind ANG)",
            lambda: with_species(t_angler_inherits))

    def t_angler_glow():
        sub = make_sub(x=0.0, depth=500.0)
        a = Anglerfish(150.0, 500.0, 0.5)
        calls = [c for c in drawn(a, sub) if c[0] == "glow"]
        pos = (engine.world_x_to_screen(sub, 150.0), engine.world_y_to_screen(sub, 500.0))
        expected = ("glow", "SCREEN", pos, lure_radius, lure_color)
        return calls == [expected], f"a distant angler should add one glow {expected!r}, got {calls!r}"
    attempt("Anglerfish adds a glow of LURE_RADIUS in LURE_COLOR when the sub is far", lambda: with_species(t_angler_glow))

    def t_angler_near():
        sub = make_sub(x=0.0, depth=500.0)
        near = [c for c in drawn(Anglerfish(lure_near_m - 20, 500.0, 0.5), sub) if c[0] == "glow"]
        far = [c for c in drawn(Anglerfish(lure_near_m + 20, 500.0, -0.5), sub) if c[0] == "glow"]
        ok = (len(near) == 1 and near[0][3] == lure_near_radius and len(far) == 1 and far[0][3] == lure_radius)
        return ok, (f"within {lure_near_m} m the glow should be {lure_near_radius} and beyond it {lure_radius}; "
                    f"got {[c[3] for c in near]!r} and {[c[3] for c in far]!r}")
    attempt("Anglerfish's glow flares to LURE_RADIUS_NEAR when the sub is within LURE_NEAR_M",
            lambda: with_species(t_angler_near))

    # --- Leviathan -------------------------------------------------------------------
    def t_lev_init():
        sub = make_sub(x=0.0, depth=1300.0)
        lev = Leviathan(50.0, 1300.0, 0.5, sub)
        ok = (issubclass(Leviathan, Creature) and (lev.x, lev.depth, lev.speed, lev.kind) == (50.0, 1300.0, 0.5, "LEV")
              and lev.prey is sub and lev.cruise_speed == 0.5)
        return ok, (f"expected a Creature subclass with x, depth, speed, kind LEV, prey (the sub), and cruise_speed 0.5; "
                    f"got prey {getattr(lev, 'prey', None)!r}, cruise_speed {getattr(lev, 'cruise_speed', None)!r}")
    attempt("Leviathan is a subclass of Creature and also stores its prey and cruise_speed",
            lambda: with_species(t_lev_init))

    def t_lev_inherited():
        sub = make_sub(x=30.0, depth=1340.0)
        lev = Leviathan(0.0, 1300.0, 0.5, sub)
        text = str(lev)
        ok = text == "LEV at 1300 m, 0.5 m/s" and close(lev.distance_to(sub), 50.0)
        return ok, (f"the Leviathan should inherit distance_to (30 m over, 40 m down is 50.0) and __str__ "
                    f"('LEV at 1300 m, 0.5 m/s'); got {text!r}")
    attempt("Leviathan inherits distance_to and __str__ without rewriting them", lambda: with_species(t_lev_inherited))

    def t_lev_sees():
        lev_args = (0.0, 1300.0, 0.5)
        sub = make_sub(x=100.0, depth=1300.0, light=True)
        lev = Leviathan(*lev_args, sub)
        lit = lev.is_hunting()
        sub.light_on = False
        dark = lev.is_hunting()
        sub.light_on = True
        sub.x = hunt_sight + 50.0
        far = lev.is_hunting()
        return bool(lit) and not dark and not far, \
            f"with the light on and the sub near it should be hunting, with the light off or the sub beyond {hunt_sight} m it should not; got {lit!r}, {dark!r}, {far!r}"
    attempt("Leviathan.is_hunting is True only for a lit sub within HUNT_SIGHT_M", lambda: with_species(t_lev_sees))

    def t_lev_right():
        sub = make_sub(x=100.0, depth=1300.0, light=True)
        lev = Leviathan(0.0, 1300.0, 0.5, sub)
        result = lev.update(1.0)
        ok = close(lev.speed, hunt_speed) and close(lev.x, hunt_speed) and result is None
        return ok, f"hunting a sub to its right, speed should be {hunt_speed} and x {hunt_speed}; got speed {lev.speed!r}, x {lev.x!r}"
    attempt("A hunting Leviathan swims toward a sub on its right at HUNT_SPEED", lambda: with_species(t_lev_right))

    def t_lev_left():
        sub = make_sub(x=-100.0, depth=1300.0, light=True)
        lev = Leviathan(0.0, 1300.0, 0.5, sub)
        lev.update(1.0)
        ok = close(lev.speed, -hunt_speed) and close(lev.x, -hunt_speed)
        return ok, f"hunting a sub to its left, speed should be {-hunt_speed} and x {-hunt_speed}; got speed {lev.speed!r}, x {lev.x!r}"
    attempt("A hunting Leviathan swims toward a sub on its left too", lambda: with_species(t_lev_left))

    def t_lev_depth():
        deep = make_sub(x=100.0, depth=1400.0, light=True)
        a = Leviathan(0.0, 1300.0, 0.5, deep)
        a.update(1.0)
        shallow = make_sub(x=100.0, depth=1200.0, light=True)
        b = Leviathan(0.0, 1300.0, 0.5, shallow)
        b.update(1.0)
        ok = close(a.depth, 1300.0 + hunt_sink) and close(b.depth, 1300.0 - hunt_sink)
        return ok, (f"it should sink {hunt_sink} m toward a deeper sub and rise {hunt_sink} m toward a shallower one; "
                    f"got {a.depth!r} and {b.depth!r}")
    attempt("A hunting Leviathan closes the depth gap, down or up, at HUNT_SINK", lambda: with_species(t_lev_depth))

    def t_lev_calm():
        sub = make_sub(x=100.0, depth=1400.0, light=False)
        lev = Leviathan(0.0, 1300.0, 0.5, sub)
        lev.update(2.0)
        calm = close(lev.x, 1.0) and close(lev.speed, 0.5) and lev.depth == 1300.0
        sub.light_on = True
        lev.update(1.0)
        sub.light_on = False
        lev.update(1.0)
        again = close(lev.speed, 0.5) and close(lev.x, 1.0 + hunt_speed + 0.5)
        return calm and again, (f"with the light off it should drift at its cruise speed (x 1.0, depth 1300.0), and "
                                f"go back to cruise speed after hunting; got {lev.x!r}, {lev.speed!r}, {lev.depth!r}")
    attempt("A Leviathan that cannot see a light drifts at its cruise speed, even after hunting",
            lambda: with_species(t_lev_calm))

    # --- make_creature ---------------------------------------------------------------
    sub0 = make_sub(x=0.0, depth=0.0)

    def t_make_special():
        got = [student.make_creature(0.0, 100.0, 0.5, sub0), student.make_creature(0.0, 500.0, -0.5, sub0),
               student.make_creature(0.0, 1500.0, 0.5, sub0)]
        types = [type(c) for c in got]
        ok = types == [Jellyfish, Anglerfish, Leviathan]
        return ok, f"JLY should give a Jellyfish, ANG an Anglerfish, and LEV a Leviathan; got {[t.__name__ for t in types]!r}"
    attempt("make_creature builds a Jellyfish for JLY, an Anglerfish for ANG, and a Leviathan for LEV",
            lambda: with_species(t_make_special))

    def t_make_plain():
        args = [(100.0, 4.0), (500.0, 4.0), (800.0, 0.5), (1000.0, 4.0), (1500.0, 4.0)]
        got = [student.make_creature(0.0, d, s, sub0) for d, s in args]
        bad = [(a, type(c).__name__) for a, c in zip(args, got) if type(c) is not Creature]
        special = type(student.make_creature(0.0, 100.0, 0.5, sub0)) is not Creature
        return not bad and special, (f"SQD, VIP, GUL, FNG, and PHT should be plain Creature objects (and a JLY should not); "
                                     f"wrong ones (args, class): {bad[:2]!r}")
    attempt("make_creature builds a plain Creature for every other species", lambda: with_species(t_make_plain))

    def t_make_values():
        sub = make_sub(x=5.0, depth=1500.0)
        a = student.make_creature(10.0, 1500.0, 0.5, sub)
        b = student.make_creature(20.0, 100.0, -1.5, sub)
        ok = ((a.x, a.depth, a.speed, a.kind) == (10.0, 1500.0, 0.5, "LEV") and a.prey is sub
              and (b.x, b.depth, b.speed, b.kind) == (20.0, 100.0, -1.5, "JLY"))
        return ok, f"the creature should carry the x, depth, speed it was given and the Leviathan should hunt the sub; got {a!s}, {b!s}"
    attempt("make_creature passes the position, speed, and the sub along to the objects it builds",
            lambda: with_species(t_make_values))

    # --- spawn_creatures ---------------------------------------------------------------
    min_dx = getattr(student, "SPAWN_MIN_DX", 130.0)
    max_dx = getattr(student, "SPAWN_MAX_DX", 240.0)
    spread = getattr(student, "SPAWN_DEPTH_SPREAD", 120.0)
    min_depth = getattr(student, "MIN_CREATURE_DEPTH", 30.0)
    max_speed = getattr(student, "MAX_CREATURE_SPEED", 6.0)
    expected_class = {"JLY": Jellyfish, "ANG": Anglerfish, "LEV": Leviathan}

    def t_spawn_classes():
        shallow = make_sub(x=0.0, depth=150.0)
        mid = make_sub(x=0.0, depth=480.0)
        deep = make_sub(x=0.0, depth=1350.0)
        bad = []
        seen = set()
        for sub in (shallow, mid, deep):
            for c in student.spawn_creatures(sub, 200):
                want = expected_class.get(c.kind, Creature)
                seen.add(type(c))
                if type(c) is not want or (want is Leviathan and c.prey is not sub):
                    bad.append((c.kind, type(c).__name__))
        ok = not bad and {Jellyfish, Anglerfish, Leviathan, Creature} <= seen
        return ok, f"spawn_creatures should build the right class for each species (and give each Leviathan its sub); wrong (kind, class): {bad[:3]!r}"
    attempt("spawn_creatures builds Jellyfish, Anglerfish, and Leviathan objects through make_creature",
            lambda: with_species(t_spawn_classes))

    def t_spawn_limits():
        sub = make_sub(x=500.0, depth=40.0)
        crowd = student.spawn_creatures(sub, 300)
        dxs = [c.x - sub.x for c in crowd]
        sides = all(min_dx <= abs(d) <= max_dx for d in dxs) and any(d < 0 for d in dxs) and any(d > 0 for d in dxs)
        depths_ok = all(max(sub.depth - spread, min_depth) - 1e-9 <= c.depth <= sub.depth + spread + 1e-9
                        for c in crowd)
        speeds_ok = all(abs(c.speed) <= max_speed + 1e-9 for c in crowd)
        counts = student.spawn_creatures(sub, 0) == [] and len(student.spawn_creatures(sub, 6)) == 6
        built = any(isinstance(c, Jellyfish) for c in crowd)
        return len(crowd) == 300 and sides and depths_ok and speeds_ok and counts and built, \
            (f"spawn_creatures should still return the right count, to either side, within the depth and speed limits, "
             f"building its creatures with make_creature; sides {sides}, depths {depths_ok}, speeds {speeds_ok}, subclasses used {built}")
    attempt("spawn_creatures still returns the right count, starting off to either side within the limits",
            lambda: with_species(t_spawn_limits))

    # --- one loop, many kinds ----------------------------------------------------------
    def t_mixed():
        sub = make_sub(x=0.0, depth=500.0, light=True)
        crowd = [Creature(20.0, 500.0, 1.0), Jellyfish(40.0, 100.0, 0.5), Anglerfish(60.0, 500.0, -0.5),
                 Leviathan(80.0, 1500.0, 0.5, sub)]
        for c in crowd:
            c.update(0.5)
        calls = []
        for c in crowd:
            calls += drawn(c, sub)
        creature_calls = [c for c in calls if c[0] == "creature"]
        texts = [str(c) for c in crowd]
        ok = len(creature_calls) == 4 and all(isinstance(t, str) and t != "" for t in texts)
        return ok, f"one loop should be able to update, draw, and describe every kind; got {len(creature_calls)} draws and {texts!r}"
    attempt("A mixed list of creatures can be updated, drawn, and printed in one loop", lambda: with_species(t_mixed))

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
