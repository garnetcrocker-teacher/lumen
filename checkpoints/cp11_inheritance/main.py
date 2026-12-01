"""
LUMEN - Checkpoint 11
Module 11: Inheritance

    Run the game:      python main.py      (press ESC or close the window to quit)
    Check your work:    python check.py

Your job in this checkpoint is three small subclasses of Creature and one function, in
the YOUR CODE section below: Jellyfish (__init__, update), Anglerfish (draw),
Leviathan (__init__, is_hunting, update), and make_creature. Then change one
line in spawn_creatures so the game builds them. The class and def lines and
docstrings are already written; fill in each body.

Until now every creature was a Creature and they all behaved alike. A
subclass starts from a class that already exists and keeps everything it has:
Creature is the superclass, and Jellyfish, Anglerfish, and Leviathan are
subclasses that each add or change a little. The Jellyfish bobs up and down.
The Anglerfish gets a wide, faint glow that spreads when you come close. The Leviathan
hunts your light.

Your Creature and Sonar classes from Checkpoint 10 are carried into the top
of this file, above your new code, because a subclass can only be written
after its superclass exists. If you did Checkpoint 10, paste your own Creature
and Sonar over the reference versions. spawn_creatures is already here with
one line for you to change.

frame() and the Game class are provided. Game loops over every creature and
calls update on each one without asking what kind it is: Python runs
whichever version of update that creature has. That is polymorphism.

Checkpoints 2 through 9 are carried into the bottom of this file as reference
versions: Checkpoint 9's seven functions, Checkpoint 8's five, Checkpoint 6's
three, Checkpoint 5's four, Checkpoint 4's four, Checkpoint 3's five, and
Checkpoint 2's intake inside `if __name__ == "__main__":`. If you did those
checkpoints, paste your own versions in over them.

Controls once it runs: DOWN dive, UP rise, LEFT/RIGHT drift sideways,
L toggle light. Something deep down hunts a lit sub. Press L to hide.
"""

import math
import os
import pickle
import random

import engine
import radio

DESCENT_RATE = 20.0

OK_COLOR = (90, 200, 150)
CAUTION_COLOR = (230, 190, 90)
BREACH_COLOR = (230, 90, 80)

TICK_STEP = 100
TICK_MAX = 2000

SONAR_RANGE_MAX = 480
SWEEP_SECONDS = 16.0
PULSE_COUNT = 4

DIVE_COUNTDOWN = 5
BEEP_FREQ = 440
BEEP_MS = 150
URGENT_THRESHOLD = 3
URGENT_FREQ = 660
DIVE_FREQ = 220
DIVE_MS = 400

DIVE_LOG_PATH = "dive_log.csv"
DIVE_LOG_HEADER = "pilot,depth,outcome"
BEST_PATH = "best_dive.txt"

CREATURE_TARGET = 6              # how many creatures the game keeps near you
SPAWN_MIN_DX = 130.0             # new creatures start this far to the side (meters)...
SPAWN_MAX_DX = 240.0             # ...up to this far
SPAWN_DEPTH_SPREAD = 120.0       # and up to this far above or below you (meters)
MIN_CREATURE_DEPTH = 30.0        # but never shallower than this
MAX_CREATURE_SPEED = 6.0         # meters per second, either direction
CULL_DISTANCE = 300.0            # creatures farther than this are dropped (meters)
SONAR_RANGE_M = SONAR_RANGE_MAX / engine.PIXELS_PER_METER   # sonar reach at full power (meters)

STILL_MOVE_M = 0.01              # the sub counts as still if it moved less than this since the last frame (meters)
QUIET_SECONDS = 6.0              # sitting still this long earns the whole sonar bonus
QUIET_BONUS = 0.5                # the biggest bonus: sonar reaches 50% farther

JELLY_BOB_M = 6.0                # a Glass Jelly bobs this far above and below its starting depth (meters)
JELLY_BOB_RATE = 1.2             # how fast it bobs (radians per second, so one bob takes about 5 seconds)

LURE_RADIUS = 70                 # the Lure Angler is wrapped in a wide, faint glow (pixels)
LURE_RADIUS_NEAR = 115            # ...and how far it spreads when the sub is close
LURE_NEAR_M = 60.0               # "close" means this near the sub (meters)
LURE_COLOR = (14, 11, 4)         # very dim on purpose: the engine adds six layers of it

HUNT_SIGHT_M = 250.0             # a Leviathan sees your light from this far (meters)
HUNT_SPEED = 9.0                 # how fast it swims sideways toward you (meters per second)
HUNT_SINK = 5.0                  # how fast it closes the depth gap (meters per second)

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

SCAN_RANGE_M = 40.0              # the scanner identifies creatures this close (meters)
GUIDE_PATH = "field_guide.dat"   # where the set of discovered species is saved

# The field guide: one entry per species, keyed by its three-letter code.
# A creature belongs to a species when BOTH bands hold it:
#   "low" <= depth < "high"                      (meters)
#   "speed_low" <= abs(speed) < "speed_high"     (meters per second)
# The depth bands overlap, so one stretch of water holds several species. The
# creature's speed tells them apart: drifters move under 2, swimmers 2 or more.
CATALOG = {
    "JLY": {"name": "Glass Jelly",   "points": 10,  "low": 0,    "high": 250,   "speed_low": 0, "speed_high": 2},
    "SQD": {"name": "Lantern Squid", "points": 20,  "low": 0,    "high": 400,   "speed_low": 2, "speed_high": 100},
    "ANG": {"name": "Lure Angler",   "points": 35,  "low": 250,  "high": 700,   "speed_low": 0, "speed_high": 2},
    "VIP": {"name": "Viperfish",     "points": 50,  "low": 400,  "high": 900,   "speed_low": 2, "speed_high": 100},
    "GUL": {"name": "Gulper Eel",    "points": 70,  "low": 700,  "high": 1200,  "speed_low": 0, "speed_high": 2},
    "FNG": {"name": "Fangtooth",     "points": 80,  "low": 900,  "high": 1200,  "speed_low": 2, "speed_high": 100},
    "LEV": {"name": "Leviathan",     "points": 150, "low": 1200, "high": 10000, "speed_low": 0, "speed_high": 2},
    "PHT": {"name": "Phantom Shark", "points": 120, "low": 1200, "high": 10000, "speed_low": 2, "speed_high": 100},
}

# What the surface station already has on record. Anything you find that is not
# in this set is new to science.
STATION_RECORDS = {"JLY", "SQD", "ANG", "VIP"}

BANNER_SECONDS = 3.0             # how long each "NEW SPECIES" banner stays on screen

game = None                      # the Game object, made on the first frame

# region Checkpoint 10 (carried over)
# ============ CHECKPOINT 10 (carried over) - reference versions ============
#  Your Creature and Sonar classes from Checkpoint 10. Working reference
#  versions, so the game runs - replace them with your own if you have them.
#  They sit above this checkpoint's code because a subclass can only be written
#  after the class it builds on.
# =============================================================================

class Creature:
    def __init__(self, x, depth, speed):
        self.x = x
        self.depth = depth
        self.speed = speed
        self.kind = species_for(depth, speed)

    def distance_to(self, sub):
        dx = self.x - sub.x
        dy = self.depth - sub.depth
        return (dx ** 2 + dy ** 2) ** 0.5

    def update(self, seconds):
        self.x += self.speed * seconds

    def draw(self, screen, sub):
        pos = (engine.world_x_to_screen(sub, self.x), engine.world_y_to_screen(sub, self.depth))
        if self.speed >= 0:
            facing = 1
        else:
            facing = -1
        engine.draw_creature(screen, pos, facing, self.kind)

    def __str__(self):
        return f"{self.kind} at {self.depth:.0f} m, {self.speed:.1f} m/s"


class Sonar:
    def __init__(self, base_range_m):
        self.base_range_m = base_range_m
        self.still_seconds = 0.0
        self.last_x = None
        self.last_depth = None

    def update(self, sub, seconds):
        if self.last_x is not None:
            dx = sub.x - self.last_x
            dy = sub.depth - self.last_depth
            if (dx ** 2 + dy ** 2) ** 0.5 < STILL_MOVE_M:
                self.still_seconds += seconds
            else:
                self.still_seconds = 0.0
        self.last_x = sub.x
        self.last_depth = sub.depth

    def range_m(self, power):
        fraction = self.still_seconds / QUIET_SECONDS
        if fraction > 1.0:
            fraction = 1.0
        return self.base_range_m * power / 100 * (1 + QUIET_BONUS * fraction)

# ============ end Checkpoint 10 =============================================
# endregion


# --- BEGIN YOUR CODE (Checkpoint 11) ----------------------------------------

class Jellyfish(Creature):
    """A Glass Jelly. It drifts like any other creature, and it also bobs up
    and down."""

    def __init__(self, x, depth, speed):
        """Do everything Creature's __init__ does: call the parent's __init__
        with super(). Then add two attributes of its own: self.anchor_depth,
        the depth it was built at (the middle of its bobbing), and self.age,
        the seconds since it was built, which starts at 0.0.
        """
        pass

    def update(self, seconds):
        """Move sideways and bob up and down. A jelly bobs around the depth it
        was built at, and a sine function makes a number swing smoothly
        between -1 and 1 as its input grows. math.sin is that function (the
        math module is already imported). The age keeps growing, so the sine
        of something based on the age rises and falls forever.

        Do these four steps:
          1. Move sideways: call the parent's update with super().
          2. Add `seconds` to self.age.
          3. Work out the offset: the sine of the age scaled by
             JELLY_BOB_RATE (how fast), scaled by JELLY_BOB_M (how far, in
             meters). That is how far above or below the anchor it is now.
          4. Set self.depth to self.anchor_depth plus the offset. Set it from
             the anchor every time. Don't add to the current depth.

        Check: built at depth 100.0 and updated once a second, the depths
        should be about 105.6, 104.1, 97.3, 94.0 at ages 1, 2, 3, 4.
        Nothing to return.
        """
        pass


class Anglerfish(Creature):
    """A Lure Angler. It is drawn like any other creature, plus a wide, faint
    glow around it that spreads farther when you come close."""

    def draw(self, screen, sub):
        """Draw the angler like any creature, then lay a glow over it. In
        order: (1) call the parent's draw with super(). (2) Find the fish's
        screen position the same way Creature.draw does (look at it in the
        carried over section above). (3) Pick the radius: LURE_RADIUS_NEAR
        when the sub is within LURE_NEAR_M meters (self.distance_to(sub) is
        inherited), otherwise LURE_RADIUS. (4) Call
        engine.draw_glow(screen, pos, radius, LURE_COLOR). LURE_COLOR is very
        dim on purpose, because the engine stacks six layers of it.
        """
        pass


class Leviathan(Creature):
    """A Leviathan. It drifts slowly until it sees your light, then it hunts
    you."""

    def __init__(self, x, depth, speed, prey):
        """Do everything Creature's __init__ does with x, depth, and speed:
        call the parent's __init__ with super(). Then add two attributes of
        its own: self.prey, the sub it hunts (the object passed in), and
        self.cruise_speed, its normal speed.
        """
        pass

    def is_hunting(self):
        """Return True when the Leviathan can see your light, False
        otherwise. Both must be true: the prey's light is on (prey.light_on)
        and the prey is within HUNT_SIGHT_M meters (use the inherited
        distance_to, passing the prey). A lit sub 100 m away is True. The
        same sub with its light off is False, and so is a lit sub 400 m away.
        """
        return False

    def update(self, seconds):
        """Chase the light, or cruise. In order: (1) ask self.is_hunting().
        (2) If hunting: set self.speed to HUNT_SPEED if the prey is to the
        right (self.prey.x is bigger than self.x), otherwise to minus
        HUNT_SPEED. Then move self.depth toward the prey's depth: add
        HUNT_SINK * seconds if the prey is deeper, subtract it if the prey is
        shallower, leave it if equal. (3) If not hunting: set self.speed back
        to self.cruise_speed (hunting overwrites speed, which is why
        __init__ saved it). (4) Either way, finish by moving sideways with the
        parent's update, using super().

        Check: at x 0.0, depth 1300.0, cruise 0.5, hunting a lit sub at x
        100.0, depth 1250.0, update(1.0) gives speed 9.0, depth 1295.0, x 9.0.
        With the light off, the next update(1.0) gives speed 0.5.
        Nothing to return.
        """
        pass


def make_creature(x, depth, speed, sub):
    """Build one creature and return it, using the right class for its
    species. In order: (1) find the species code with species_for. (2) "JLY"
    is a Jellyfish and "ANG" is an Anglerfish, both built with x, depth, and
    speed. (3) "LEV" is a Leviathan, which takes one more argument: the sub it
    hunts, which is the `sub` this function was given. (4) Every other
    species is a plain Creature. Right now every creature is a plain
    Creature, so the game looks the same until you change this.
    """
    return Creature(x, depth, speed)


def spawn_creatures(sub, count):
    """Checkpoint 10's spawn_creatures, given to you again. Paste your own
    over it if you like. Change ONE line: where each new creature is built,
    call make_creature instead of building a plain Creature, so the game
    spawns your subclasses.
    """
    new_creatures = []
    for i in range(count):
        side = random.choice((-1, 1))
        x = sub.x + side * random.uniform(SPAWN_MIN_DX, SPAWN_MAX_DX)
        depth = random.uniform(sub.depth - SPAWN_DEPTH_SPREAD,
                               sub.depth + SPAWN_DEPTH_SPREAD)
        depth = max(depth, MIN_CREATURE_DEPTH)
        speed = random.uniform(-MAX_CREATURE_SPEED, MAX_CREATURE_SPEED)
        new_creatures.append(Creature(x, depth, speed))
    return new_creatures

# --- END YOUR CODE -----------------------------------------------------------



# ============ Provided: the Game, the radio, and the frame =================
#  Nothing here to change. Game is a class you can read as a worked example:
#  it keeps everything the game remembers between frames in one object, and
#  frame() uses your classes and spawn_creatures through it. Notice that the
#  loops below call creature.update and creature.draw on every creature
#  without checking its kind. Each object runs its own version of the method.
#  That is polymorphism. frame() also uses isinstance to find the Leviathans.
# =============================================================================

def distance_of(sub, creature):
    """creature.distance_to(sub), except that an answer that isn't a number
    counts as very far away, so one unfinished method can't crash the game."""
    d = creature.distance_to(sub)
    if isinstance(d, (int, float)):
        return d
    return 1e9


class Game:
    """Everything the game remembers from one frame to the next."""

    def __init__(self):
        self.creatures = []                      # a list of Creature objects
        self.sonar = Sonar(SONAR_RANGE_M)        # your Sonar
        self.discovered = load_field_guide()     # the set of species found so far
        if not isinstance(self.discovered, set):
            self.discovered = set()
        self.dive_id = None                      # this dive's ID, made on the first frame
        self.dive_id_ready = False               # True once that has been done
        self.banner_queue = []                   # banners waiting for their turn on screen
        self.banner_text = ""                    # the banner on screen right now
        self.banner_until = 0.0                  # engine.now() when that banner disappears

    def step_creatures(self, sub, seconds):
        """Move every creature, drop the ones that are far away, and spawn
        new ones to keep a crowd near the sub. The list holds a mix of
        Creature, Jellyfish, Anglerfish, and Leviathan objects, and this
        loop treats them all the same."""
        for creature in self.creatures:
            creature.update(seconds)
        keepers = []
        for creature in self.creatures:
            if distance_of(sub, creature) <= CULL_DISTANCE:
                keepers.append(creature)
        self.creatures = keepers
        if len(self.creatures) < CREATURE_TARGET:
            new_creatures = spawn_creatures(sub, CREATURE_TARGET - len(self.creatures))
            if isinstance(new_creatures, list):
                self.creatures = self.creatures + new_creatures

    def sonar_range(self, sub):
        """How far the sonar reaches right now, in meters. If your range_m
        doesn't give a number, the plain full-power reach is used."""
        reach = self.sonar.range_m(sub.power)
        if isinstance(reach, (int, float)):
            return reach
        return SONAR_RANGE_M * sub.power / 100

    def add_banner(self, text):
        self.banner_queue.append(text)

    def draw_banner(self):
        """Show the next banner when the last one is done, fading each one in and out."""
        if engine.now() >= self.banner_until and len(self.banner_queue) > 0:
            self.banner_text = self.banner_queue.pop(0)
            self.banner_until = engine.now() + BANNER_SECONDS
        seconds_left = self.banner_until - engine.now()
        if seconds_left > 0:
            fade = min(1.0, (BANNER_SECONDS - seconds_left) / 0.3, seconds_left / 0.5)
            engine.draw_hud_text(self.banner_text, (engine.WIDTH // 2, 156), size=18,
                                 anchor="midtop", color=(240, 200, 100), alpha=int(255 * fade))


def nearest_creature(sub, creatures):
    """The creature closest to the sub and how far away it is, or (None, 0.0)."""
    best = None
    best_distance = 0.0
    for creature in creatures:
        d = distance_of(sub, creature)
        if best is None or d < best_distance:
            best = creature
            best_distance = d
    return best, best_distance


def nearest_hunter(sub, creatures):
    """The closest Leviathan that is hunting the sub and how far away it is,
    or (None, 0.0). isinstance(creature, Leviathan) is True for a Leviathan
    and False for every other kind of creature."""
    best = None
    best_distance = 0.0
    for creature in creatures:
        if isinstance(creature, Leviathan) and creature.is_hunting():
            d = distance_of(sub, creature)
            if best is None or d < best_distance:
                best = creature
                best_distance = d
    return best, best_distance


def radio_events(sub, game, contact_count, sonar_range):
    """Call once a frame. Sends a message when something happens on screen, and
    lets the radio make an occasional random call."""
    creature, distance = nearest_creature(sub, game.creatures)
    side = ""
    near_text = ""
    if creature is not None:
        if creature.x < sub.x:
            side = "LEFT"
        else:
            side = "RIGHT"
        near_text = str(int(distance)) + " M " + side

    # things that happen to you
    if engine.now() > 2.0 and not radio.sent("start"):
        name = str(clean_name(sub.pilot)).upper()
        radio.send_once("start", "SURFACE",
                        "SURFACE TO LUMEN. " + str(game.dive_id) + " IS CLEAR TO DIVE. GOOD LUCK, " + name + ".")
    # These warn you every time it happens: if you recharge at the base and your
    # oxygen runs low again later, you hear about it again.
    oxygen = oxygen_state(sub.oxygen)
    radio.alert("o2_low", oxygen != "GOOD", "SURFACE", "OXYGEN IS LOW. HEAD UP WHEN YOU CAN.")
    radio.alert("o2_critical", oxygen == "CRITICAL", "SURFACE", "OXYGEN IS CRITICAL. GO UP NOW.")
    radio.alert("hull", hull_status(sub.depth, sub.rated_depth) != "OK", "SURFACE",
                "YOU ARE PAST YOUR HULL RATING. EVERY SECOND COSTS YOU.")
    radio.alert("power", sub.power < 20.0, "SURFACE", "BATTERY IS LOW. YOUR LIGHT WILL GO OUT SOON.")
    radio.alert("base", distance_to_base(sub) == "IN RANGE", "SURFACE",
                "THE RECHARGE BASE IS RIGHT THERE. DOCK AND REFILL.", 120.0)
    hunter, hunter_distance = nearest_hunter(sub, game.creatures)
    radio.alert("hunted", hunter is not None, "UNKNOWN", "I SEE YOUR LIGHT.", 40.0)

    # things on sonar and in the dark
    new_contact = radio.rising("contact", contact_count > 0)
    if new_contact and creature is not None:
        radio.send_every("contact", 75.0, "SURFACE",
                         "SONAR SHOWS A CONTACT " + str(int(distance)) + " M TO YOUR " + side + ".")
    if not sub.light_on and sub.depth > 150.0 and creature is not None and distance < 30.0:
        radio.send_every("dark", 75.0, "SURFACE",
                         "SOMETHING IS " + near_text + " OF YOU, AND YOUR LIGHT IS OFF.")

    # an occasional random call, chosen by depth and by what is around you
    sonar_distance = None
    if creature is not None and distance <= sonar_range:
        sonar_distance = distance
    radio.chatter(sub.depth, sub.light_on, sonar_distance, side)


def discovery_events(found, complete):
    """Call when the scanner finds new species. SURFACE logs them and says
    which ones are new to science, and something else is listening
    when the deepest one turns up."""
    names = ""
    for code in found:
        names += " " + CATALOG[code]["name"].upper()
        if code not in STATION_RECORDS:
            names += ", NEW TO SCIENCE"
        names += "."
    if "LEV" in found:
        radio.send("UNKNOWN", "THAT ONE IS STILL SMALL.", urgent=True)
    text = "NEW SPECIES LOGGED:" + names
    if complete:
        text += " THE GUIDE IS COMPLETE."
    radio.send("SURFACE", text, urgent=True)


def report_count(report, key):
    """How many species compare_guides put under this key, or 0 if it didn't."""
    value = report.get(key)
    if isinstance(value, (set, list)):
        return len(value)
    return 0


def frame(sub, screen):
    """The engine calls this ~60 times a second. Nothing to change here."""
    global game
    if game is None:
        game = Game()
    seconds = engine.dt()
    game.step_creatures(sub, seconds)
    game.sonar.update(sub, seconds)
    for creature in game.creatures:
        creature.draw(screen, sub)
    hunter, hunter_distance = nearest_hunter(sub, game.creatures)
    if hunter is not None:
        closeness = max(0.0, 1.0 - hunter_distance / HUNT_SIGHT_M)
        engine.draw_vignette((190, 30, 30), 40 + 140 * closeness)
        engine.draw_hud_text("SOMETHING IS HUNTING YOUR LIGHT. PRESS L.", (engine.WIDTH // 2, 178),
                             size=13, anchor="midtop", color=BREACH_COLOR)

    found = scan_creatures(sub, game.creatures, game.discovered)
    if not isinstance(found, list):
        found = []
    found = [code for code in found if code in CATALOG]
    if len(found) > 0:
        save_field_guide(game.discovered)
        complete = set(CATALOG) <= game.discovered
        for code in found:
            text = "NEW SPECIES: " + CATALOG[code]["name"] + "   +" + str(CATALOG[code]["points"])
            if code not in STATION_RECORDS:
                text += "   NEW TO SCIENCE"
            game.add_banner(text)
        if complete:
            game.add_banner("FIELD GUIDE COMPLETE")
        discovery_events(found, complete)

    sonar_range = game.sonar_range(sub)
    draw_sonar_rings(screen, sub)
    if sonar_range >= 1:
        engine.draw_ring(screen, (engine.WIDTH // 2, engine.SUB_SCREEN_Y),
                         sonar_range * engine.PIXELS_PER_METER, color=(45, 95, 115), width=1)
    draw_depth_ticks(screen, sub)

    hull = hull_status(sub.depth, sub.rated_depth)
    oxy = oxygen_state(sub.oxygen)
    alert = overall_alert(hull, oxy)

    draw_dashboard(screen, sub, alert)

    heard = []
    distances = []
    for creature in game.creatures:
        d = distance_of(sub, creature)
        if d <= sonar_range:
            heard.append(creature)
            distances.append(d)
    distances.sort()
    contact_text = f"CONTACTS: {len(distances)}"
    if len(distances) > 0:
        contact_text += "   NEAREST: " + format_distance(distances[0])
    engine.draw_hud_text(contact_text, (engine.WIDTH // 2, 104), size=13,
                         anchor="midtop", color=(120, 140, 155))

    if not game.dive_id_ready:
        pilot_name = clean_name(sub.pilot)
        if not isinstance(pilot_name, str):
            pilot_name = ""
        game.dive_id = make_dive_id(pilot_name, load_dive_stats()[0] + 1)
        game.dive_id_ready = True
    if isinstance(game.dive_id, str) and parse_dive_id(game.dive_id) is not None:
        id_text, id_color = "DIVE " + game.dive_id, (150, 165, 178)
    else:
        id_text, id_color = "DIVE ID ERROR", BREACH_COLOR
    engine.draw_hud_text(id_text, (engine.WIDTH - 16, 34), size=13,
                         anchor="topright", color=id_color)

    radio_events(sub, game, len(distances), sonar_range)

    # Every packet the radio receives goes through YOUR two functions, first
    # unwrap_transmission and then decode_transmission, before it is shown.
    packet = radio.next_packet()
    if packet is not None:
        sender, shift, raw = packet
        body = unwrap_transmission(raw)
        if body is None:
            text = "SIGNAL LOST"
        else:
            text = decode_transmission(body, shift)
        if not isinstance(text, str):
            text = "(your function returned no text)"
        radio.show(sender, text)
    radio.draw()

    counts = census(heard)
    if not isinstance(counts, dict):
        counts = {}
    nearby = "NEARBY:"
    for code in counts:
        nearby += f"  {code} x{counts[code]}"
    if len(counts) == 0:
        nearby += "  none"
    engine.draw_hud_text(nearby, (engine.WIDTH // 2, 122), size=13,
                         anchor="midtop", color=(120, 140, 155))
    closest, closest_distance = nearest_creature(sub, heard)
    if closest is not None:
        try:
            label = str(closest)
        except TypeError:
            label = "(your __str__ returned no text)"
        engine.draw_hud_text("TRACKING: " + label, (engine.WIDTH // 2, 138), size=13,
                             anchor="midtop", color=(150, 190, 210))

    engine.draw_hud_text(f"FIELD GUIDE  {len(game.discovered)} / {len(CATALOG)}", (16, 172),
                         size=13, color=(150, 190, 210))
    engine.draw_hud_text(f"GUIDE VALUE  {collection_score(game.discovered)}", (16, 190),
                         size=13, color=(120, 140, 155))
    report = compare_guides(game.discovered, STATION_RECORDS)
    if not isinstance(report, dict):
        report = {}
    engine.draw_hud_text(f"STATION CONFIRMED  {report_count(report, 'confirmed')}", (16, 214),
                         size=13, color=(120, 140, 155))
    engine.draw_hud_text(f"NEW TO SCIENCE  {report_count(report, 'new_to_science')}", (16, 232),
                         size=13, color=(240, 200, 100))
    engine.draw_hud_text(f"STATION LEADS  {report_count(report, 'leads')}", (16, 250),
                         size=13, color=(120, 140, 155))

    engine.draw_hud_text(f"SONAR RANGE  {sonar_range:.0f} m", (16, 274), size=13,
                         color=(150, 190, 210))
    full_range = SONAR_RANGE_M * sub.power / 100
    bonus = 0.0
    if full_range > 0:
        bonus = (sonar_range / full_range - 1) * 100
    if bonus >= 1:
        engine.draw_hud_text(f"QUIET BONUS  +{bonus:.0f}%", (16, 292), size=13, color=(90, 200, 150))
    else:
        engine.draw_hud_text("HOLD STILL FOR MORE RANGE", (16, 292), size=13, color=(120, 140, 155))

    game.draw_banner()

    handle_controls(sub)


# region Checkpoint 9 (carried over)
# ============ CHECKPOINT 9 (carried over) - reference versions =============
#  Your seven functions from Checkpoint 9. Working reference versions, so the
#  game runs - replace any of them with your own if you have them. census and
#  scan_creatures are rewritten in this checkpoint: they use creature.kind and
#  creature.distance_to(sub) from your Creature class instead of tuples.
# =============================================================================

def species_for(depth, speed):
    for code in CATALOG:
        entry = CATALOG[code]
        if entry["low"] <= depth < entry["high"] and entry["speed_low"] <= abs(speed) < entry["speed_high"]:
            return code
    return ""


def census(creatures):
    counts = {}
    for creature in creatures:
        code = creature.kind
        if code in counts:
            counts[code] += 1
        else:
            counts[code] = 1
    return counts


def scan_creatures(sub, creatures, discovered):
    new_codes = []
    for creature in creatures:
        if creature.distance_to(sub) <= SCAN_RANGE_M:
            code = creature.kind
            if code not in discovered:
                discovered.add(code)
                new_codes.append(code)
    new_codes.sort()
    return new_codes


def collection_score(discovered):
    total = 0
    for code in discovered:
        total += CATALOG[code]["points"]
    return total


def compare_guides(mine, station):
    return {"confirmed": mine & station,
            "new_to_science": mine - station,
            "leads": station - mine,
            "all": mine | station}


def save_field_guide(discovered, path=GUIDE_PATH):
    with open(path, "wb") as f:
        pickle.dump(discovered, f)


def load_field_guide(path=GUIDE_PATH):
    try:
        with open(path, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return set()

# ============ end Checkpoint 9 ==============================================
# endregion


# region Checkpoint 8 (carried over)
# ============ CHECKPOINT 8 (carried over) - reference versions =============
#  Your five functions from Checkpoint 8. Working reference versions, so the
#  game runs - replace any of them with your own if you have them.
# =============================================================================

def clean_name(raw):
    words = raw.split()
    if len(words) == 0:
        return "Unknown"
    cleaned = ""
    for word in words:
        if cleaned != "":
            cleaned += " "
        cleaned += word[0].upper() + word[1:].lower()
    return cleaned


def make_dive_id(name, number):
    initials = ""
    for word in name.split():
        initials += word[0].upper()
    return f"{initials}-{number:04d}"


def parse_dive_id(dive_id):
    if len(dive_id) < 6:
        return None
    initials = dive_id[:-5]
    hyphen = dive_id[-5]
    digits = dive_id[-4:]
    if hyphen != "-" or not digits.isdigit():
        return None
    if not initials.isalpha() or not initials.isupper():
        return None
    return initials, int(digits)


def unwrap_transmission(packet):
    if packet.startswith(">>") and packet.endswith("<<"):
        return packet[2:-2]
    return None


def decode_transmission(message, shift):
    decoded = ""
    for ch in message:
        if ch.isalpha():
            position = ALPHABET.find(ch.upper())
            letter = ALPHABET[(position - shift) % 26]
            if ch.islower():
                letter = letter.lower()
            decoded += letter
        else:
            decoded += ch
    return decoded

# ============ end Checkpoint 8 ==============================================
# endregion


# region Checkpoint 6 (carried over)
# ============ CHECKPOINT 6 (carried over) - reference versions =============
#  Your three functions from Checkpoint 6. Working reference versions, so the
#  game runs - replace any of them with your own if you have them.
# =============================================================================

def save_dive_log(pilot, depth, alive, path=DIVE_LOG_PATH):
    is_new = not os.path.exists(path)
    outcome = "SURVIVED" if alive else "LOST"
    with open(path, "a") as f:
        if is_new:
            f.write(DIVE_LOG_HEADER + "\n")
        f.write(f"{pilot},{depth},{outcome}\n")


def load_dive_stats(path=DIVE_LOG_PATH):
    try:
        with open(path, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        return 0, 0.0, 0.0, 0.0

    count = 0
    total = 0.0
    minimum = None
    maximum = None
    for line in lines[1:]:
        fields = line.strip().split(",")
        try:
            depth = float(fields[1])
        except ValueError:
            continue
        count += 1
        total += depth
        if minimum is None or depth < minimum:
            minimum = depth
        if maximum is None or depth > maximum:
            maximum = depth

    if count == 0:
        return 0, 0.0, 0.0, 0.0
    return count, total / count, minimum, maximum


def save_best_dive(pilot, depth, alive, path=BEST_PATH):
    if not alive:
        return

    try:
        with open(path, "r") as f:
            lines = f.readlines()
        current_best = float(lines[1].split()[1])
    except FileNotFoundError:
        current_best = None

    if current_best is None or depth > current_best:
        with open(path, "w") as f:
            f.write(f"Pilot: {pilot}\n")
            f.write(f"Depth: {depth} m\n")

# ============ end Checkpoint 6 ==============================================
# endregion


# region Checkpoint 5 (carried over)
# ============ CHECKPOINT 5 (carried over) - reference versions =============
#  Your four functions from Checkpoint 5. Working reference versions, so the
#  game runs - replace any of them with your own if you have them.
# =============================================================================

def format_distance(meters):
    if meters < 1000:
        return f"{meters:.0f} m"
    else:
        return f"{meters / 1000:.1f} km"


def distance_to_base(sub):
    dx = sub.x - sub.base_x
    dy = sub.depth - sub.base_depth
    distance = (dx ** 2 + dy ** 2) ** 0.5
    edge_m = distance - sub.base_radius
    if edge_m <= 0:
        return "IN RANGE"
    return format_distance(edge_m)


def draw_dashboard(screen, sub, alert):
    engine.draw_hull_status(screen, hull_status(sub.depth, sub.rated_depth))
    engine.draw_hud_text("O2: " + oxygen_state(sub.oxygen), (engine.WIDTH // 2, 46),
                         size=15, anchor="midtop", color=(150, 190, 210))
    if alert == "DANGER":
        color = (230, 90, 80)
    elif alert == "WARNING":
        color = (230, 190, 90)
    else:
        color = (90, 200, 150)
    engine.draw_hud_text(f"STATUS: {alert}", (engine.WIDTH // 2, 66), size=14,
                         anchor="midtop", color=color)
    engine.draw_hud_text("DOWN dive   UP rise   LEFT/RIGHT drift   L light   ESC quit",
                         (16, engine.HEIGHT - 26), size=13, color=(120, 140, 155))
    engine.draw_hud_text("DRIFTED: " + format_distance(sub.total_drift),
                         (engine.WIDTH - 16, engine.HEIGHT - 26), size=13,
                         anchor="topright", color=(120, 140, 155))
    engine.draw_hud_text("BASE: " + distance_to_base(sub),
                         (engine.WIDTH // 2, 86), size=13,
                         anchor="midtop", color=(120, 140, 155))


def handle_controls(sub):
    if engine.key_down("DOWN") and can_descend(sub.ballast, sub.power, sub.hull):
        sub.descending = True
    if engine.key_down("UP"):
        sub.ascending = True
    if engine.key_down("LEFT"):
        sub.moving_left = True
    if engine.key_down("RIGHT"):
        sub.moving_right = True
    if engine.key_pressed("L"):
        sub.light_on = not sub.light_on

# ============ end Checkpoint 5 ==============================================
# endregion


# region Checkpoint 4 (carried over)
# ============ CHECKPOINT 4 (carried over) - reference versions =============
#  Your four functions from Checkpoint 4. Working reference versions, so the
#  game runs - replace any of them with your own if you have them.
# =============================================================================

def read_valid_depth():
    depth = int(input("Target depth (m): "))
    while depth < 1 or depth > 6000:
        print("Out of range - enter 1 to 6000.")
        depth = int(input("Target depth (m): "))
    return depth


def countdown_to_dive(seconds):
    while seconds > 0:
        print(f"T-minus {seconds}...")
        if seconds <= URGENT_THRESHOLD:
            engine.play_tone(URGENT_FREQ, BEEP_MS)
        else:
            engine.play_tone(BEEP_FREQ, BEEP_MS)
        engine.wait(1)
        seconds -= 1
    print("DIVE.")
    engine.play_tone(DIVE_FREQ, DIVE_MS)


def draw_depth_ticks(screen, sub):
    for d in range(0, TICK_MAX + 1, TICK_STEP):
        status = hull_status(d, sub.rated_depth)
        if status == "OK":
            color = OK_COLOR
        elif status == "CAUTION":
            color = CAUTION_COLOR
        else:
            color = BREACH_COLOR
        y = engine.world_y_to_screen(sub, d)
        engine.draw_tick(screen, y, d, color)


def draw_sonar_rings(screen, sub):
    sonar_range = sub.power * (SONAR_RANGE_MAX / 100)
    for i in range(PULSE_COUNT):
        offset = i / PULSE_COUNT
        fraction = (engine.now() / SWEEP_SECONDS + offset) % 1.0
        radius = fraction * SONAR_RANGE_MAX
        if radius <= sonar_range:
            engine.draw_ring(screen, (engine.WIDTH // 2, engine.SUB_SCREEN_Y), radius)

# ============ end Checkpoint 4 ==============================================
# endregion


# region Checkpoint 3 (carried over)
# ============ CHECKPOINT 3 (carried over) - reference versions =============
#  Your five functions from Checkpoint 3. Working reference versions, so the
#  game runs - replace any of them with your own if you have them.
# =============================================================================

def clamp_battery(battery_pct):
    if battery_pct > 100:
        return 100
    return battery_pct


def hull_status(depth_m, rated_m):
    if depth_m < rated_m:
        return "OK"
    elif depth_m < 1.5 * rated_m:
        return "CAUTION"
    else:
        return "BREACH"


def oxygen_state(oxygen_pct):
    if oxygen_pct > 50:
        return "GOOD"
    elif oxygen_pct > 15:
        return "LOW"
    else:
        return "CRITICAL"


def can_descend(ballast_kg, power_pct, hull_pct):
    return ballast_kg > 0 and power_pct > 0 and hull_pct > 0


def overall_alert(hull_label, oxygen_label):
    if hull_label == "BREACH" or oxygen_label == "CRITICAL":
        return "DANGER"
    elif hull_label == "CAUTION" or oxygen_label == "LOW":
        return "WARNING"
    else:
        return "SAFE"

# ============ end Checkpoint 3 ==============================================
# endregion


# ============ CHECKPOINT 2 (carried over) - reference version ==============
#  Your pre-dive intake from Checkpoint 2. Working reference version, so the
#  game runs - replace it with your own if you have it.
# =============================================================================
if __name__ == "__main__":
    count, average, minimum, maximum = load_dive_stats()

    print("=" * 40)
    print("        LUMEN  -  PRE-DIVE INTAKE")
    print("=" * 40)
    if count > 0:
        print(f"{count} dive(s) logged - best {maximum:.1f} m, "
              f"average {average:.1f} m, shallowest {minimum:.1f} m.")
    else:
        print("No dives logged yet - this will be the first.")
    print()

    pilot = input("Pilot name: ")
    target_depth = read_valid_depth()
    ballast_kg = float(input("Ballast (kg): "))
    battery_pct = clamp_battery(float(input("Battery (%): ")))
    descent_seconds = target_depth / DESCENT_RATE

    print()
    print("--- DIVE PLAN ---")
    print("Pilot:         ", pilot)
    print("Target depth:  ", target_depth, "m")
    print("Ballast:       ", ballast_kg, "kg")
    print("Battery:       ", battery_pct, "%")
    print(f"Descent time:   {descent_seconds:.1f} s")

    engine.save_diveplan(pilot, target_depth, ballast_kg, battery_pct)
    # ============ end Checkpoint 2 ============

    print()
    countdown_to_dive(DIVE_COUNTDOWN)
    sub = engine.run(frame)      # launch the dive with the plan you just entered
    save_dive_log(pilot, sub.depth, sub.alive)
    save_best_dive(pilot, sub.depth, sub.alive)
