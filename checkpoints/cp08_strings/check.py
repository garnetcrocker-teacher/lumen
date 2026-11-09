"""
Checkpoint 8 auto-check.   Run:  python check.py

Imports the five functions from main.py (clean_name, make_dive_id,
parse_dive_id, unwrap_transmission, decode_transmission) and exercises them
directly, plus a few packets from radio.py. No window opens. Paste the final score into Canvas.
"""

import os

os.environ["LUMEN_HEADLESS"] = "1"

TOTAL_CHECKS = 23

results = []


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


def main():
    try:
        import main as student
    except Exception as exc:
        print(f"  [FAIL] could not import main.py: {exc!r}")
        return _report(0, TOTAL_CHECKS)

    needed = ("clean_name", "make_dive_id", "parse_dive_id",
              "unwrap_transmission", "decode_transmission")
    for fn in needed:
        if not hasattr(student, fn):
            print(f"  [FAIL] main.py has no function called {fn}()")
            return _report(0, TOTAL_CHECKS)

    def same(got, expected):
        return got == expected and type(got) is type(expected), \
            f"expected {expected!r}, got {got!r}"

    # --- clean_name --------------------------------------------------------------
    attempt("clean_name fixes spacing and capitals ('  nova   RAE ' -> 'Nova Rae')",
            lambda: same(student.clean_name("  nova   RAE "), "Nova Rae"))

    def t_clean_single():
        got = [student.clean_name("KAI"), student.clean_name("x"), student.clean_name("  ana")]
        return got == ["Kai", "X", "Ana"], f"expected ['Kai', 'X', 'Ana'], got {got!r}"
    attempt("clean_name capitalizes a one-word name in any case ('KAI' -> 'Kai')", t_clean_single)

    attempt("clean_name squeezes tabs and long runs of spaces down to one space",
            lambda: same(student.clean_name("mary \t jane      watson"), "Mary Jane Watson"))

    attempt("clean_name leaves a clean name alone ('Nova Rae')",
            lambda: same(student.clean_name("Nova Rae"), "Nova Rae"))

    def t_clean_blank():
        got = [student.clean_name(""), student.clean_name("     ")]
        return got == ["Unknown", "Unknown"], f"expected 'Unknown' for both, got {got!r}"
    attempt("clean_name returns 'Unknown' for an empty or all-space name", t_clean_blank)

    # --- make_dive_id ------------------------------------------------------------
    attempt("make_dive_id builds initials, a hyphen, and a 4-digit number ('Nova Rae', 7)",
            lambda: same(student.make_dive_id("Nova Rae", 7), "NR-0007"))

    attempt("make_dive_id pads a short number with zeros and works for one name ('kai', 42)",
            lambda: same(student.make_dive_id("kai", 42), "K-0042"))

    attempt("make_dive_id uses the first letter of every word ('Mary Jane Watson', 123)",
            lambda: same(student.make_dive_id("Mary Jane Watson", 123), "MJW-0123"))

    attempt("make_dive_id does not cut off a 4-digit number ('ada lovelace', 1234)",
            lambda: same(student.make_dive_id("ada lovelace", 1234), "AL-1234"))

    # --- parse_dive_id -----------------------------------------------------------
    def t_parse_basic():
        got = student.parse_dive_id("NR-0007")
        ok = (isinstance(got, tuple) and len(got) == 2 and got[0] == "NR"
              and got[1] == 7 and type(got[1]) is int)
        return ok, f"expected ('NR', 7) with the number as an int, got {got!r}"
    attempt("parse_dive_id returns (initials, number) with the number as an int", t_parse_basic)

    def t_parse_more():
        got = [student.parse_dive_id("MJW-0123"), student.parse_dive_id("K-1234"),
               student.parse_dive_id("AB-0000")]
        expected = [("MJW", 123), ("K", 1234), ("AB", 0)]
        return got == expected, f"expected {expected}, got {got!r}"
    attempt("parse_dive_id handles 1 to 3 initials and leading zeros", t_parse_more)

    def t_parse_shape():
        bad = ["", "0007", "-007", "NR0007", "NR-007", "NR-00071", "-0007", "NR-", "NR-0007-"]
        got = [(b, student.parse_dive_id(b)) for b in bad if student.parse_dive_id(b) is not None]
        return not got, f"these should return None: {got!r}"
    attempt("parse_dive_id returns None for the wrong shape (no hyphen, wrong digit count)",
            t_parse_shape)

    def t_parse_chars():
        bad = ["nr-0007", "N1-0007", "NR-00a7", "NR-0 07", "N-R-0007", "Nr-0007",
               "@R-0007", "R[-0007"]       # characters just outside A-Z
        got = [(b, student.parse_dive_id(b)) for b in bad if student.parse_dive_id(b) is not None]
        return not got, f"these should return None: {got!r}"
    attempt("parse_dive_id returns None for lower case, non-letter initials, or non-digits",
            t_parse_chars)

    def t_parse_round():
        cases = [("Nova Rae", 7), ("Kai", 3141), ("Mary Jane Watson", 88)]
        got = []
        for name, number in cases:
            made = student.make_dive_id(name, number)
            parsed = student.parse_dive_id(made)
            initials = "".join(word[0] for word in name.split())
            got.append(parsed == (initials, number))
        return all(got), f"parse_dive_id(make_dive_id(...)) should give the pieces back; {got}"
    attempt("parse_dive_id reads back what make_dive_id built", t_parse_round)

    # --- unwrap_transmission -----------------------------------------------------
    def t_unwrap_ok():
        got = [student.unwrap_transmission(">>KHOOR<<"), student.unwrap_transmission(">><<"),
               student.unwrap_transmission(">>HELLO, WORLD 7!<<")]
        expected = ["KHOOR", "", "HELLO, WORLD 7!"]
        return got == expected, f"expected {expected}, got {got!r}"
    attempt("unwrap_transmission returns the text between >> and <<", t_unwrap_ok)

    def t_unwrap_bad():
        bad = ["KHOOR", ">>KHOOR", "KHOOR<<", ">KHOOR<", "<<KHOOR>>", "", ">>"]
        got = [(b, student.unwrap_transmission(b)) for b in bad
               if student.unwrap_transmission(b) is not None]
        return not got, f"these damaged packets should return None: {got!r}"
    attempt("unwrap_transmission returns None for a damaged packet", t_unwrap_bad)

    def t_unwrap_inner():
        got = [student.unwrap_transmission(">>A<B>C<<"), student.unwrap_transmission(">><HELP><<"),
               student.unwrap_transmission(">>>HELLO<<<"), student.unwrap_transmission(">><<<")]
        expected = ["A<B>C", "<HELP>", ">HELLO<", "<"]
        return got == expected, f"expected {expected}, got {got!r}"
    attempt("unwrap_transmission keeps any < or > in the message, even at its ends", t_unwrap_inner)

    # --- decode_transmission -----------------------------------------------------
    def t_decode_basic():
        got = [student.decode_transmission("KHOOR", 3),
               student.decode_transmission("FRPSXWHU", 3)]
        return got == ["HELLO", "COMPUTER"], f"expected ['HELLO', 'COMPUTER'], got {got!r}"
    attempt("decode_transmission shifts each letter back ('KHOOR', 3 -> 'HELLO')", t_decode_basic)

    def t_decode_wrap():
        got = [student.decode_transmission("ABC", 3), student.decode_transmission("A", 1),
               student.decode_transmission("CAB", 2)]
        return got == ["XYZ", "Z", "AYZ"], f"expected ['XYZ', 'Z', 'AYZ'], got {got!r}"
    attempt("decode_transmission wraps from A back around to Z ('ABC', 3 -> 'XYZ')", t_decode_wrap)

    def t_decode_case():
        got = [student.decode_transmission("Khoor, Zruog", 3),
               student.decode_transmission("khoor", 3)]
        expected = ["Hello, World", "hello"]
        return got == expected, f"expected {expected}, got {got!r}"
    attempt("decode_transmission keeps each letter's upper or lower case", t_decode_case)

    def t_decode_other():
        got = student.decode_transmission("R1 S2-T3! ?", 1)
        return got == "Q1 R2-S3! ?", f"expected 'Q1 R2-S3! ?', got {got!r}"
    attempt("decode_transmission leaves digits, spaces, and punctuation alone", t_decode_other)

    def t_decode_zero():
        got = [student.decode_transmission("HELLO", 0), student.decode_transmission("", 5)]
        return got == ["HELLO", ""], f"expected ['HELLO', ''], got {got!r}"
    attempt("decode_transmission with shift 0 changes nothing, and an empty message stays empty",
            t_decode_zero)

    # --- the real radio ----------------------------------------------------------
    def t_radio():
        import radio
        texts = [line[2] for line in radio.SURFACE_LINES + radio.LANTERN_LINES + radio.UNKNOWN_LINES]
        bad = []
        for i in range(25):
            text = texts[i % len(texts)]
            radio.send("UNKNOWN", text)              # UNKNOWN packets are never damaged
            sender, shift, packet = radio.next_packet()
            body = student.unwrap_transmission(packet)
            decoded = student.decode_transmission(body, shift) if body is not None else None
            if decoded != text:
                bad.append((shift, packet, decoded))
        return not bad, f"packets from radio.py should decode back to the original; first miss {bad[:1]!r}"
    attempt("unwrap_transmission and decode_transmission read the packets radio.py really sends",
            t_radio)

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
