"""
LUMEN - Checkpoint 9
Module 9: Dictionaries and Sets

    Run the game:      python main.py      (press ESC or close the window to quit)
    Check your work:    python check.py

Your job this week is the seven functions in the YOUR CODE section below:
species_for, census, scan_creatures, collection_score, compare_guides,
save_field_guide, load_field_guide. The def lines and docstrings are
already written; fill in each body.

The ocean now has a field guide. CATALOG is a dictionary with one entry
per species. Each entry holds the species' name, the points it is worth,
the band of depths it lives in, and the band of speeds it moves at. A
creature's species depends on both its depth and its speed. Your scanner
identifies any creature that comes within SCAN_RANGE_M meters, and every
species you find for the first time is added to the set `discovered` and
scored. The set is saved to field_guide.dat, so what you found on one dive
is still there on the next. The surface station keeps its own records,
STATION_RECORDS, and compares them with your guide. The left side of the
screen shows your progress, and the line under CONTACTS shows which species
your sonar can hear right now. New finds are announced on the radio too.

frame() is provided and new this week. It calls your functions for you.

Checkpoints 2 through 8 are carried into the bottom of this file as
reference versions: Checkpoint 8's five functions (clean_name,
make_dive_id, parse_dive_id, unwrap_transmission, decode_transmission),
Checkpoint 7's six, Checkpoint 6's three, Checkpoint 5's four,
Checkpoint 4's four, Checkpoint 3's five, and Checkpoint 2's intake
inside `if __name__ == "__main__":`. If you did those checkpoints, paste
your own versions in over them.

Controls once it runs: DOWN dive, UP rise, LEFT/RIGHT drift sideways,
L toggle light.
"""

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

creatures = []                   # a list of (x, depth, speed) tuples

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

this_dive_id = None              # this dive's ID, made on the first frame
dive_id_ready = False            # True once that has been done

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

discovered = None                # the set of species codes found so far, loaded on the first frame
banner_queue = []                # banners waiting for their turn on screen
banner_text = ""                 # the banner on screen right now
banner_until = 0.0               # engine.now() when that banner disappears

# --- BEGIN YOUR CODE (Checkpoint 9) -----------------------------------------

def species_for(depth, speed):
    """Return the code of the species for a creature at this depth moving at
    this speed. Every entry in CATALOG has a depth band ("low" up to but not
    including "high") and a speed band ("speed_low" up to but not including
    "speed_high"). The creature belongs to the species whose two bands both
    hold it. A creature swimming left has a negative speed, but only how fast
    it moves counts, so use the magnitude of the speed.

    The depth bands overlap, and the speed tells the species apart: 100 m at
    0.5 m/s gives "JLY", and 100 m at 3 m/s gives "SQD". Loop over the
    dictionary and look at each entry's values. Return the key (the code),
    not the entry.
    """
    return ""


def census(creatures):
    """Count the creatures in `creatures` by species. Return a dictionary
    that maps each species code to how many creatures of that species are
    in the list, like {"JLY": 2, "SQD": 1}. Only species that appear get
    an entry, and an empty list gives an empty dictionary.

    A creature is (x, depth, speed), and its species comes from its depth
    and speed (use species_for). A key that isn't in the dictionary yet has
    to be added before it can be counted up.
    """
    return {}


def scan_creatures(sub, creatures, discovered):
    """Scan the creatures near the sub. Every creature within SCAN_RANGE_M
    meters (straight-line distance, depth included) is identified by its
    species. Species that are not in the set `discovered` yet are new:
    add them to that set, and return their codes as a list in alphabetical
    order. A species that shows up more than once is still only returned
    once. If nothing new is in range, return an empty list.

    Change the set you were given; don't make a new one. Use
    distance_to_creature from Checkpoint 7 for the distance.
    """
    return []


def collection_score(discovered):
    """Return the total points of every species in the set `discovered`,
    taken from CATALOG. An empty set is worth 0.
    """
    return 0


def compare_guides(mine, station):
    """Compare your field guide with the station's records. `mine` and
    `station` are both sets of species codes. Return a dictionary with these
    four keys, each holding a set:

        "confirmed"       species you found that the station has on record too
        "new_to_science"  species you found that the station does not have
        "leads"           species the station has that you have not found yet
        "all"             every species either of you has

    Build each one with set math. Don't change `mine` or `station`.
    """
    return {}


def save_field_guide(discovered, path=GUIDE_PATH):
    """Save the set `discovered` to the file at `path` so it survives
    between runs. The pickle module saves a whole Python object in one
    call and loads it back as the same kind of object. It reads and writes
    bytes, not text, so the file is opened in binary mode.

    Void. Nothing to return.
    """
    pass


def load_field_guide(path=GUIDE_PATH):
    """Load the set that save_field_guide saved at `path` and return it. If
    the file doesn't exist yet (the very first run), return an empty set.
    """
    return None

# --- END YOUR CODE -----------------------------------------------------------



# ============ Provided: what the radio says, and when ======================
#  radio.py scrambles each message, queues it, and fades it on and off the
#  screen. This is where the game decides what is worth a call. You don't
#  write any of it.
# =============================================================================

def nearest_creature(sub, creatures):
    """The creature closest to the sub and how far away it is, or (None, 0.0)."""
    best = None
    best_distance = 0.0
    for creature in creatures:
        d = distance_to_creature(sub, creature)
        if best is None or d < best_distance:
            best = creature
            best_distance = d
    return best, best_distance


def radio_events(sub, creatures, contact_count):
    """Call once a frame. Sends a message when something happens on screen, and
    lets the radio make an occasional random call."""
    creature, distance = nearest_creature(sub, creatures)
    side = ""
    near_text = ""
    if creature is not None:
        if creature[0] < sub.x:
            side = "LEFT"
        else:
            side = "RIGHT"
        near_text = str(int(distance)) + " M " + side

    # things that happen to you
    if engine.now() > 2.0 and not radio.sent("start"):
        name = str(clean_name(sub.pilot)).upper()
        radio.send_once("start", "SURFACE",
                        "SURFACE TO LUMEN. " + str(this_dive_id) + " IS CLEAR TO DIVE. GOOD LUCK, " + name + ".")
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
    if creature is not None and distance <= SONAR_RANGE_M:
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

# ============ end Provided: what the radio says, and when ===================


def frame(sub, screen):
    """The engine calls this ~60 times a second. New this week, and nothing
    to change here."""
    global creatures, this_dive_id, dive_id_ready
    global discovered, banner_text, banner_until
    update_creatures(creatures, engine.dt())
    creatures = cull_creatures(sub, creatures)
    if len(creatures) < CREATURE_TARGET:
        creatures = creatures + spawn_creatures(sub, CREATURE_TARGET - len(creatures))
    draw_creatures(screen, sub, creatures)

    if discovered is None:
        discovered = load_field_guide()
        if not isinstance(discovered, set):
            discovered = set()
    found = scan_creatures(sub, creatures, discovered)
    if not isinstance(found, list):
        found = []
    found = [code for code in found if code in CATALOG]
    if len(found) > 0:
        save_field_guide(discovered)
        complete = set(CATALOG) <= discovered
        for code in found:
            text = "NEW SPECIES: " + CATALOG[code]["name"] + "   +" + str(CATALOG[code]["points"])
            if code not in STATION_RECORDS:
                text += "   NEW TO SCIENCE"
            banner_queue.append(text)
        if complete:
            banner_queue.append("FIELD GUIDE COMPLETE")
        discovery_events(found, complete)

    draw_sonar_rings(screen, sub)
    draw_depth_ticks(screen, sub)

    hull = hull_status(sub.depth, sub.rated_depth)
    oxy = oxygen_state(sub.oxygen)
    alert = overall_alert(hull, oxy)

    draw_dashboard(screen, sub, alert)

    contacts = sonar_contacts(sub, creatures)
    contact_text = f"CONTACTS: {len(contacts)}"
    if len(contacts) > 0:
        contact_text += "   NEAREST: " + format_distance(contacts[0])
    engine.draw_hud_text(contact_text, (engine.WIDTH // 2, 104), size=13,
                         anchor="midtop", color=(120, 140, 155))

    if not dive_id_ready:
        pilot_name = clean_name(sub.pilot)
        if not isinstance(pilot_name, str):
            pilot_name = ""
        this_dive_id = make_dive_id(pilot_name, load_dive_stats()[0] + 1)
        dive_id_ready = True
    if isinstance(this_dive_id, str) and parse_dive_id(this_dive_id) is not None:
        id_text, id_color = "DIVE " + this_dive_id, (150, 165, 178)
    else:
        id_text, id_color = "DIVE ID ERROR", BREACH_COLOR
    engine.draw_hud_text(id_text, (engine.WIDTH - 16, 34), size=13,
                         anchor="topright", color=id_color)

    radio_events(sub, creatures, len(contacts))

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

    heard = []
    sonar_range = SONAR_RANGE_M * sub.power / 100
    for creature in creatures:
        if distance_to_creature(sub, creature) <= sonar_range:
            heard.append(creature)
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

    engine.draw_hud_text(f"FIELD GUIDE  {len(discovered)} / {len(CATALOG)}", (16, 172),
                         size=13, color=(150, 190, 210))
    engine.draw_hud_text(f"GUIDE VALUE  {collection_score(discovered)}", (16, 190),
                         size=13, color=(120, 140, 155))
    report = compare_guides(discovered, STATION_RECORDS)
    if not isinstance(report, dict):
        report = {}
    engine.draw_hud_text(f"STATION CONFIRMED  {report_count(report, 'confirmed')}", (16, 214),
                         size=13, color=(120, 140, 155))
    engine.draw_hud_text(f"NEW TO SCIENCE  {report_count(report, 'new_to_science')}", (16, 232),
                         size=13, color=(240, 200, 100))
    engine.draw_hud_text(f"STATION LEADS  {report_count(report, 'leads')}", (16, 250),
                         size=13, color=(120, 140, 155))
    if engine.now() >= banner_until and len(banner_queue) > 0:
        banner_text = banner_queue.pop(0)
        banner_until = engine.now() + BANNER_SECONDS
    seconds_left = banner_until - engine.now()
    if seconds_left > 0:
        fade = min(1.0, (BANNER_SECONDS - seconds_left) / 0.3, seconds_left / 0.5)
        engine.draw_hud_text(banner_text, (engine.WIDTH // 2, 156), size=18,
                             anchor="midtop", color=(240, 200, 100), alpha=int(255 * fade))

    handle_controls(sub)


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


# region Checkpoint 7 (carried over)
# ============ CHECKPOINT 7 (carried over) - reference versions =============
#  Your six functions from Checkpoint 7. Working reference versions, so the
#  game runs - replace any of them with your own if you have them.
# =============================================================================

def spawn_creatures(sub, count):
    new_creatures = []
    for i in range(count):
        side = random.choice((-1, 1))
        x = sub.x + side * random.uniform(SPAWN_MIN_DX, SPAWN_MAX_DX)
        depth = random.uniform(sub.depth - SPAWN_DEPTH_SPREAD,
                               sub.depth + SPAWN_DEPTH_SPREAD)
        depth = max(depth, MIN_CREATURE_DEPTH)
        speed = random.uniform(-MAX_CREATURE_SPEED, MAX_CREATURE_SPEED)
        new_creatures.append((x, depth, speed))
    return new_creatures


def distance_to_creature(sub, creature):
    x, depth, speed = creature
    dx = x - sub.x
    dy = depth - sub.depth
    return (dx ** 2 + dy ** 2) ** 0.5


def update_creatures(creatures, seconds):
    for i in range(len(creatures)):
        x, depth, speed = creatures[i]
        creatures[i] = (x + speed * seconds, depth, speed)


def cull_creatures(sub, creatures):
    keepers = []
    for creature in creatures:
        if distance_to_creature(sub, creature) <= CULL_DISTANCE:
            keepers.append(creature)
    return keepers


def sonar_contacts(sub, creatures):
    sonar_range = SONAR_RANGE_M * sub.power / 100
    distances = []
    for creature in creatures:
        d = distance_to_creature(sub, creature)
        if d <= sonar_range:
            distances.append(d)
    distances.sort()
    return distances


def draw_creatures(screen, sub, creatures):
    for creature in creatures:
        x, depth, speed = creature
        pos = (engine.world_x_to_screen(sub, x), engine.world_y_to_screen(sub, depth))
        if speed >= 0:
            facing = 1
        else:
            facing = -1
        engine.draw_creature(screen, pos, facing)

# ============ end Checkpoint 7 ==============================================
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
