"""
Final Project crash check.   Run:  python check.py

THIS IS NOT A GRADE. Unlike the checkpoints, the Final Project is not graded
by a program, so passing this check does not mean you earned any credit.
It does one thing: it plays your game for you, with no window, and tells you
if it crashes. Your grade comes from your feature and your video.

How it plays: it dives to four depths (50, 450, 900, and 1350 m), turns the
light on and off, drifts left and right, and presses every key the game
knows (including any you add), over and over. A crash that only happens on
one key, or only at one depth, gets found and reported with the line number.
"""

import os
import random
import traceback

os.environ["LUMEN_HEADLESS"] = "1"

SCENES = [(50, True, 300), (450, True, 300), (900, False, 240), (1350, True, 360)]


def play(student, engine, pygame):
    """Run the real game loop with scripted keys. Returns None, or a message."""
    if not hasattr(student, "frame"):
        return "main.py has no frame(sub, screen) function, so there is nothing to play"
    pygame.init()
    screen = pygame.display.set_mode((engine.WIDTH, engine.HEIGHT))
    engine._state.screen = screen
    sub = engine.Submarine(engine.DEFAULT_DIVEPLAN)
    keys = [engine._KEYMAP[name] for name in engine._KEYMAP]
    random.seed(11)
    for depth, light, frames in SCENES:
        sub.depth = float(depth)
        sub.light_on = light
        for i in range(frames):
            engine._state.dt = 1 / 60
            engine._state.t += 1 / 60
            engine._state.frame += 1
            # scripted keys: a different key pressed every 10 frames, sideways drifting, and some diving
            engine._held.clear()
            engine._pressed = set()
            if i % 10 == 0:
                key = keys[(i // 10) % len(keys)]
                engine._pressed.add(key)
                engine._held.add(key)
            drift = "RIGHT" if (i // 90) % 2 == 0 else "LEFT"
            if drift in engine._KEYMAP:
                engine._held.add(engine._KEYMAP[drift])
            if "DOWN" in engine._KEYMAP and i % 60 < 20:
                engine._held.add(engine._KEYMAP["DOWN"])
            sub.oxygen = max(sub.oxygen, 40.0)
            sub.power = max(sub.power, 40.0)
            try:
                engine._update_systems(sub)
                engine._hud_surface().fill((0, 0, 0, 0))
                engine._draw_background(screen, sub)
                engine._draw_snow(screen, sub)
                student.frame(sub, screen)
                engine._draw_submarine(screen, sub)
                engine._draw_darkness(screen, sub)
                screen.blit(engine._state.hud_surface, (0, 0))
            except Exception:
                last = traceback.format_exc().strip().splitlines()
                where = [ln.strip() for ln in last if ln.strip().startswith("File") and "check.py" not in ln]
                place = where[-1] if where else ""
                return (f"The game crashed at about {depth} m, on frame {i + 1} of that stretch.\n"
                        f"  {last[-1]}" + (f"\n  {place}" if place else ""))
    return None


def main():
    print()
    print("  Final Project crash check (this is not a grade)")
    print("  ------------------------------------------------")
    try:
        import main as student
        import engine
        import pygame
    except Exception as exc:
        print(f"  CRASH: could not load the game: {exc!r}")
        return _report(False)
    try:
        problem = play(student, engine, pygame)
    except Exception as exc:
        problem = f"The check could not start the game: {exc!r}"
    if problem is None:
        print("  No crashes found in about 1,200 frames of play.")
        return _report(True)
    print("  CRASH FOUND")
    print("  " + problem.replace("\n", "\n  "))
    return _report(False)


def _report(ok):
    print()
    if ok:
        print("  That is all this check does. It cannot tell you whether your feature")
        print("  is good, noticeable, or something you can explain, and passing it does")
        print("  not earn you any points. Play your game yourself, too.")
    else:
        print("  Fix the crash and run this again. A game that crashes will lose points.")


if __name__ == "__main__":
    main()
