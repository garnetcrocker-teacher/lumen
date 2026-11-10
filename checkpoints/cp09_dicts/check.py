"""
Checkpoint 9 auto-check.   Run:  python check.py

Imports the seven functions from main.py (species_for, census,
scan_creatures, collection_score, compare_guides, save_field_guide,
load_field_guide) and exercises them directly. No window opens. Paste the
final score into Canvas.
"""

import os
import pickle
import shutil
import tempfile

os.environ["LUMEN_HEADLESS"] = "1"

TOTAL_CHECKS = 29

results = []

# The field guide this checkpoint ships with, written out independently of main.py:
# (code, depth low, depth high, speed low, speed high, points)
SPECIES = [("JLY", 0, 250, 0, 2, 10), ("SQD", 0, 400, 2, 100, 20),
           ("ANG", 250, 700, 0, 2, 35), ("VIP", 400, 900, 2, 100, 50),
           ("GUL", 700, 1200, 0, 2, 70), ("FNG", 900, 1200, 2, 100, 80),
           ("LEV", 1200, 10000, 0, 2, 150), ("PHT", 1200, 10000, 2, 100, 120)]
POINTS = {code: pts for code, _, _, _, _, pts in SPECIES}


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
    for code, low, high, slow, fast, _ in SPECIES:
        if low <= depth < high and slow <= abs(speed) < fast:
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

    needed = ("species_for", "census", "scan_creatures", "collection_score",
              "compare_guides", "save_field_guide", "load_field_guide")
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
        a bug in species_for doesn't also fail the checks built on it."""
        old_species = student.species_for
        old_distance = getattr(student, "distance_to_creature", None)
        if species:
            student.species_for = ref_species
        if distance:
            student.distance_to_creature = ref_distance
        try:
            return test()
        finally:
            student.species_for = old_species
            if old_distance is not None:
                student.distance_to_creature = old_distance

    # --- species_for -------------------------------------------------------------
    def t_species(cases):
        """cases: (depth, speed, expected code)"""
        def run():
            got = [(d, s, student.species_for(d, s), c) for d, s, c in cases]
            bad = [(d, s, g, c) for d, s, g, c in got if g != c]
            return not bad, f"(depth, speed, got, expected) mismatches: {bad[:3]!r}"
        return run

    attempt("species_for finds the slow drifters near the surface ('JLY' at 0 m and 100 m)",
            t_species([(0, 0, "JLY"), (100, 0.5, "JLY"), (0.0, 1.0, "JLY"), (249.9, 1.9, "JLY")]))
    attempt("species_for finds the fast swimmers near the surface ('SQD' at 100 m and 399 m)",
            t_species([(0, 3, "SQD"), (100, 5.0, "SQD"), (200, 2.5, "SQD"), (399.9, 6, "SQD")]))
    attempt("species_for uses speed to tell apart species at the same depth",
            t_species([(300, 0.5, "ANG"), (300, 4, "SQD"), (500, 1, "ANG"), (500, 3, "VIP"),
                       (800, 1, "GUL"), (800, 3, "VIP"), (1000, 0.5, "GUL"), (1000, 5, "FNG")]))
    attempt("species_for treats a creature swimming left (negative speed) like one swimming right, "
            "and 2.0 counts as a swimmer",
            t_species([(100, -0.5, "JLY"), (100, -3, "SQD"), (500, -1, "ANG"), (500, -4, "VIP"),
                       (100, 1.99, "JLY"), (100, 2.0, "SQD"), (100, -2.0, "SQD")]))
    attempt("species_for puts a depth exactly on a band's low edge in that band, down to the deepest species",
            t_species([(249.9, 1, "JLY"), (250, 1, "ANG"), (399.9, 3, "SQD"), (400, 3, "VIP"),
                       (699.9, 1, "ANG"), (700, 1, "GUL"), (899.9, 3, "VIP"), (900, 3, "FNG"),
                       (1199, 3, "FNG"), (1200, 3, "PHT"), (1199, 1, "GUL"), (1200, 1, "LEV"),
                       (4000, 0, "LEV"), (9999, 6, "PHT")]))

    # --- census ------------------------------------------------------------------
    def t_census_mixed():
        def run():
            creatures = [(0.0, 10.0, 1.0), (5.0, 200.0, 3.0), (9.0, 50.0, 0.5),
                         (1.0, 700.0, 4.0), (2.0, 100.0, -1.0)]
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
            got = student.census([(0.0, 400.0, 1.0), (30.0, 450.0, -0.5), (-9.0, 590.0, 0.0),
                                  (4.0, 300.0, 1.5)])
            return got == {"ANG": 4}, f"expected {{'ANG': 4}}, got {got!r}"
        return with_reference(run)
    attempt("census only has an entry for species that appear (no zero counts)", t_census_one)

    def t_census_split():
        def run():
            got = student.census([(0.0, 1000.0, 1.0), (3.0, 1000.0, 3.0), (0.0, 1000.0, -3.0),
                                  (0.0, 1500.0, 0.0), (0.0, 1500.0, 5.0)])
            expected = {"GUL": 1, "FNG": 2, "LEV": 1, "PHT": 1}
            return got == expected, f"expected {expected}, got {got!r}"
        return with_reference(run)
    attempt("census counts same-depth creatures as different species when their speeds differ",
            t_census_split)

    # --- scan_creatures ----------------------------------------------------------
    sub = make_sub(x=0.0, depth=160.0)
    near_sqd = (20.0, 170.0, 3.0)       # 22 m away, depth 170, fast: squid
    near_jly = (0.0, 130.0, -1.0)       # 30 m away, depth 130, slow: jelly
    far_ang = (0.0, 400.0, 0.5)         # 240 m away: angler
    far_side = (200.0, 160.0, 0.0)      # 200 m to the side: jelly
    far_depth = (0.0, 220.0, 4.0)       # same x but 60 m deeper: squid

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
            inside = (0.0, 340.0 - 0.95 * scan_m, 3.0)     # just inside the range: squid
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
            crowd = [near_sqd, (5.0, 160.0, 3.5), (-10.0, 175.0, -2.0), (0.0, 150.0, 5.0)]
            result = student.scan_creatures(sub, crowd, found)
            return result == ["SQD"] and found == {"SQD"}, \
                f"four squid in range should give ['SQD'] once, got {result!r}"
        return with_reference(run, distance=True)
    attempt("scan_creatures returns a species once even when several are in range", t_scan_dupes)

    def t_scan_speeds():
        def run():
            here = make_sub(x=0.0, depth=300.0)
            pair = [(10.0, 300.0, 0.5), (-10.0, 300.0, 3.0), (0.0, 310.0, -3.0)]
            found = set()
            result = student.scan_creatures(here, pair, found)
            ok = result == ["ANG", "SQD"] and found == {"ANG", "SQD"}
            return ok, f"a drifter and two swimmers at 300 m should give ['ANG', 'SQD'], got {result!r}"
        return with_reference(run, distance=True)
    attempt("scan_creatures counts two creatures at the same depth as different species when "
            "their speeds differ", t_scan_speeds)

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
        return got == 535 and type(got) is int, f"all eight species are worth 535, got {got!r}"
    attempt("collection_score of every species is 535, as an int", t_score_all)

    # --- compare_guides ----------------------------------------------------------
    mine = {"JLY", "SQD", "GUL", "PHT"}
    station = {"JLY", "SQD", "ANG", "VIP"}

    def t_compare_shape():
        got = student.compare_guides(set(mine), set(station))
        keys = {"confirmed", "new_to_science", "leads", "all"}
        ok = (type(got) is dict and set(got) == keys
              and all(isinstance(got[k], set) for k in keys if k in got))
        return ok, f"expected a dictionary with exactly the keys {sorted(keys)}, each a set, got {got!r}"
    attempt("compare_guides returns a dictionary with the four keys, each holding a set",
            t_compare_shape)

    def t_compare_key(key, expected):
        def run():
            got = student.compare_guides(set(mine), set(station)).get(key)
            return got == expected, f"'{key}' should be {sorted(expected)}, got {got!r}"
        return run
    attempt("compare_guides 'confirmed' holds the species in both guides",
            t_compare_key("confirmed", {"JLY", "SQD"}))
    attempt("compare_guides 'new_to_science' holds the species only you found",
            t_compare_key("new_to_science", {"GUL", "PHT"}))
    attempt("compare_guides 'leads' holds the species only the station has",
            t_compare_key("leads", {"ANG", "VIP"}))
    attempt("compare_guides 'all' holds every species from both",
            t_compare_key("all", {"JLY", "SQD", "GUL", "PHT", "ANG", "VIP"}))

    def t_compare_edges():
        both = {"JLY", "ANG"}
        same = student.compare_guides(set(both), set(both))
        none = student.compare_guides(set(), set(station))
        ok = (same.get("confirmed") == both and same.get("new_to_science") == set()
              and same.get("leads") == set() and same.get("all") == both
              and none.get("confirmed") == set() and none.get("new_to_science") == set()
              and none.get("leads") == station and none.get("all") == station)
        return ok, f"identical guides: {same!r}; empty guide: {none!r}"
    attempt("compare_guides handles identical guides and an empty guide", t_compare_edges)

    def t_compare_unchanged():
        a, b = set(mine), set(station)
        result = student.compare_guides(a, b)
        ok = a == mine and b == station and isinstance(result, dict) and len(result) == 4
        return ok, f"the sets passed in were changed: {a!r} and {b!r}"
    attempt("compare_guides leaves the two sets you passed in unchanged", t_compare_unchanged)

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
