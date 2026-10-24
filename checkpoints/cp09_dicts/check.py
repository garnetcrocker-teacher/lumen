"""
Checkpoint 9 auto-check.   Run:  python check.py

Imports the six functions from main.py (species_for_depth, census,
scan_creatures, collection_score, save_field_guide, load_field_guide) and
exercises them directly. No window opens. Paste the final score into Canvas.
"""

import os
import pickle
import shutil
import tempfile

os.environ["LUMEN_HEADLESS"] = "1"

TOTAL_CHECKS = 20

results = []

# The field guide this checkpoint ships with, written out independently of main.py.
BANDS = [("JLY", 0, 150), ("SQD", 150, 350), ("ANG", 350, 600),
         ("VIP", 600, 900), ("GUL", 900, 1200), ("LEV", 1200, 10000)]
POINTS = {"JLY": 10, "SQD": 20, "ANG": 35, "VIP": 50, "GUL": 80, "LEV": 150}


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


def ref_species(depth):
    for code, low, high in BANDS:
        if low <= depth < high:
            return code
    return ""


def ref_distance(sub, creature):
    return ((creature[0] - sub.x) ** 2 + (creature[1] - sub.depth) ** 2) ** 0.5


def main():
    try:
        import main as student
    except Exception as exc:
        print(f"  [FAIL] could not import main.py: {exc!r}")
        return _report(0, TOTAL_CHECKS)

    needed = ("species_for_depth", "census", "scan_creatures", "collection_score",
              "save_field_guide", "load_field_guide")
    for fn in needed:
        if not hasattr(student, fn):
            print(f"  [FAIL] main.py has no function called {fn}()")
            return _report(0, TOTAL_CHECKS)

    import engine

    scan_m = getattr(student, "SCAN_RANGE_M", 40.0)

    def make_sub(x=0.0, depth=0.0):
        sub = engine.Submarine(engine.DEFAULT_DIVEPLAN)
        sub.x = x
        sub.depth = depth
        return sub

    def with_reference(test, species=True, distance=False):
        """Run a test with the earlier functions swapped for known-good ones, so
        a bug in species_for_depth doesn't also fail the checks built on it."""
        old_species = student.species_for_depth
        old_distance = getattr(student, "distance_to_creature", None)
        if species:
            student.species_for_depth = ref_species
        if distance:
            student.distance_to_creature = ref_distance
        try:
            return test()
        finally:
            student.species_for_depth = old_species
            if old_distance is not None:
                student.distance_to_creature = old_distance

    # --- species_for_depth -------------------------------------------------------
    def t_species(depths_and_codes):
        def run():
            got = [(d, student.species_for_depth(d)) for d, _ in depths_and_codes]
            bad = [(d, g, c) for (d, g), (_, c) in zip(got, depths_and_codes) if g != c]
            return not bad, f"(depth, got, expected) mismatches: {bad[:3]!r}"
        return run

    attempt("species_for_depth finds the shallow species ('JLY' at 0 m and 100 m)",
            t_species([(0, "JLY"), (100, "JLY"), (0.0, "JLY")]))
    attempt("species_for_depth puts a depth exactly on a band's low edge in that band (150 -> 'SQD')",
            t_species([(149.9, "JLY"), (150, "SQD"), (349.9, "SQD"), (350, "ANG")]))
    attempt("species_for_depth works for the middle bands (ANG, VIP, GUL)",
            t_species([(599, "ANG"), (600, "VIP"), (899, "VIP"), (900, "GUL"), (1199, "GUL")]))
    attempt("species_for_depth finds the deepest species ('LEV' from 1200 m down)",
            t_species([(1200, "LEV"), (4000, "LEV"), (9999, "LEV")]))

    # --- census ------------------------------------------------------------------
    def t_census_mixed():
        def run():
            creatures = [(0.0, 10.0, 1.0), (5.0, 200.0, -1.0), (9.0, 50.0, 2.0),
                         (1.0, 700.0, 0.0), (2.0, 100.0, 3.0)]
            got = student.census(creatures)
            expected = {"JLY": 3, "SQD": 1, "VIP": 1}
            empty = student.census([])
            ok = (type(got) is dict and got == expected and type(empty) is dict
                  and empty == {} and creatures[0] == (0.0, 10.0, 1.0))
            return ok, f"expected {expected}, got {got!r}; empty list gave {empty!r}"
        return with_reference(run)
    attempt("census counts the creatures of each species (and gives {} for an empty list)",
            t_census_mixed)

    def t_census_one():
        def run():
            got = student.census([(0.0, 400.0, 1.0), (30.0, 450.0, -2.0), (-9.0, 590.0, 0.0),
                                  (4.0, 350.0, 5.0)])
            return got == {"ANG": 4}, f"expected {{'ANG': 4}}, got {got!r}"
        return with_reference(run)
    attempt("census only has an entry for species that appear (no zero counts)", t_census_one)

    def t_census_deep():
        def run():
            got = student.census([(0.0, 1500.0, 1.0), (3.0, 1250.0, 1.0), (0.0, 950.0, 0.0),
                                  (0.0, 1210.0, 4.0)])
            expected = {"LEV": 3, "GUL": 1}
            return got == expected, f"expected {expected}, got {got!r}"
        return with_reference(run)
    attempt("census ignores x and speed and counts the deep species (GUL, LEV)", t_census_deep)

    # --- scan_creatures ----------------------------------------------------------
    sub = make_sub(x=0.0, depth=160.0)
    near_sqd = (20.0, 170.0, 1.0)       # 22 m away, depth 170: squid
    near_jly = (0.0, 130.0, -1.0)       # 30 m away, depth 130: jelly
    far_ang = (0.0, 400.0, 0.0)         # 240 m away: angler
    far_side = (200.0, 160.0, 0.0)      # 200 m to the side: squid
    far_depth = (0.0, 220.0, 0.0)       # same x but 60 m deeper: squid

    def t_scan_new():
        def run():
            found = set()
            result = student.scan_creatures(sub, [near_sqd, far_ang, near_jly], found)
            ok = result == ["JLY", "SQD"] and found == {"JLY", "SQD"}
            return ok, f"expected ['JLY', 'SQD'] and a set of both, got {result!r} and {found!r}"
        return with_reference(run, distance=True)
    attempt("scan_creatures returns the new species in range, alphabetical, and adds them to the set",
            t_scan_new)

    def t_scan_far():
        def run():
            found = set()
            result = student.scan_creatures(sub, [far_ang, far_side, near_jly, far_depth], found)
            ok = result == ["JLY"] and found == {"JLY"}
            return ok, f"only the jelly is in range; got {result!r} and {found!r}"
        return with_reference(run, distance=True)
    attempt("scan_creatures ignores creatures out of range, including ones far away in depth",
            t_scan_far)

    def t_scan_edge():
        def run():
            deep = make_sub(x=0.0, depth=340.0)
            inside = (0.0, 340.0 - 0.95 * scan_m, 0.0)     # just inside the range: squid
            outside = (0.0, 340.0 + 1.05 * scan_m, 0.0)    # just outside it: angler
            found = set()
            result = student.scan_creatures(deep, [outside, inside], found)
            return result == ["SQD"] and found == {"SQD"}, \
                f"SCAN_RANGE_M is {scan_m}; expected ['SQD'], got {result!r} and {found!r}"
        return with_reference(run, distance=True)
    attempt("scan_creatures uses SCAN_RANGE_M as the cutoff", t_scan_edge)

    def t_scan_twice():
        def run():
            found = set()
            first = student.scan_creatures(sub, [near_sqd, near_jly], found)
            second = student.scan_creatures(sub, [near_sqd, near_jly], found)
            ok = first == ["JLY", "SQD"] and second == [] and found == {"JLY", "SQD"}
            return ok, f"first {first!r}, second {second!r} (should be []), set {found!r}"
        return with_reference(run, distance=True)
    attempt("scan_creatures returns an empty list when nothing new is in range", t_scan_twice)

    def t_scan_known():
        def run():
            found = {"SQD"}
            result = student.scan_creatures(sub, [near_sqd, near_jly], found)
            ok = result == ["JLY"] and found == {"JLY", "SQD"}
            return ok, f"expected ['JLY'] and both in the set, got {result!r} and {found!r}"
        return with_reference(run, distance=True)
    attempt("scan_creatures leaves out species that are already in the set", t_scan_known)

    def t_scan_dupes():
        def run():
            found = set()
            crowd = [near_sqd, (5.0, 160.0, 1.0), (-10.0, 175.0, 2.0), (0.0, 150.0, 0.0)]
            result = student.scan_creatures(sub, crowd, found)
            return result == ["SQD"] and found == {"SQD"}, \
                f"four squid in range should give ['SQD'] once, got {result!r}"
        return with_reference(run, distance=True)
    attempt("scan_creatures returns a species once even when several are in range", t_scan_dupes)

    # --- collection_score --------------------------------------------------------
    def t_score_small():
        got = [student.collection_score(set()), student.collection_score({"JLY"}),
               student.collection_score({"VIP"})]
        return got == [0, 10, 50], f"expected [0, 10, 50], got {got!r}"
    attempt("collection_score adds up the points ({} -> 0, {'JLY'} -> 10, {'VIP'} -> 50)",
            t_score_small)

    def t_score_several():
        got = student.collection_score({"JLY", "SQD", "LEV"})
        return got == 180, f"10 + 20 + 150 = 180, got {got!r}"
    attempt("collection_score sums several species ({'JLY', 'SQD', 'LEV'} -> 180)",
            t_score_several)

    def t_score_all():
        got = student.collection_score(set(POINTS))
        return got == 345 and type(got) is int, f"all six species are worth 345, got {got!r}"
    attempt("collection_score of every species is 345, as an int", t_score_all)

    # --- save_field_guide / load_field_guide ---------------------------------------
    tmp = tempfile.mkdtemp(prefix="lumen_cp09_")
    path = os.path.join(tmp, "guide.dat")

    def t_save_pickle():
        student.save_field_guide({"JLY", "LEV"}, path)
        with open(path, "rb") as f:
            loaded = pickle.load(f)
        return loaded == {"JLY", "LEV"} and isinstance(loaded, set), \
            f"pickle.load on the saved file should give {{'JLY', 'LEV'}}, got {loaded!r}"
    attempt("save_field_guide writes the set to the file with pickle", t_save_pickle)

    def t_round_trip():
        student.save_field_guide({"SQD", "ANG", "GUL"}, path)
        loaded = student.load_field_guide(path)
        loaded.add("JLY")
        ok = isinstance(loaded, set) and loaded == {"SQD", "ANG", "GUL", "JLY"}
        return ok, f"expected a set of SQD, ANG, GUL (plus the JLY just added), got {loaded!r}"
    attempt("load_field_guide gives back the saved set as a real set", t_round_trip)

    def t_load_missing():
        got = student.load_field_guide(os.path.join(tmp, "never_saved.dat"))
        return isinstance(got, set) and len(got) == 0, f"expected set(), got {got!r}"
    attempt("load_field_guide returns an empty set when the file doesn't exist yet", t_load_missing)

    def t_overwrite():
        student.save_field_guide({"JLY", "SQD", "ANG", "VIP"}, path)
        student.save_field_guide({"GUL"}, path)
        loaded = student.load_field_guide(path)
        return loaded == {"GUL"}, f"the second save should replace the first, got {loaded!r}"
    attempt("save_field_guide replaces what was in the file before", t_overwrite)

    shutil.rmtree(tmp, ignore_errors=True)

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
