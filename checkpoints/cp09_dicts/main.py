"""
LUMEN - Checkpoint 9
Module 9: Dictionaries and Sets

    Run the game:      python main.py      (press ESC or close the window to quit)
    Check your work:    python check.py

Your job this week is the six functions in the YOUR CODE section below:
species_for_depth, census, scan_creatures, collection_score,
save_field_guide, load_field_guide. The def lines and docstrings are
already written; fill in each body.

The ocean now has a field guide. CATALOG is a dictionary with one entry
per species. Each entry holds the species' name, the points it is worth,
and the band of depths it lives in. Your scanner identifies any creature
that comes within SCAN_RANGE_M meters, and every species you find for the
first time is added to the set `discovered` and scored. The set is saved
to field_guide.dat, so what you found on one dive is still there on the
next. The left side of the screen shows your progress, and the line under
CONTACTS shows which species are nearby right now.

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

# The radio. A message fades in, stays for a while, and fades out.
RADIO_FADE_IN = 1.2              # seconds to fade in
RADIO_HOLD_BASE = 3.0            # seconds it stays, plus a little more for each character
RADIO_HOLD_PER_CHAR = 0.07
RADIO_FADE_OUT = 1.8             # seconds to fade out
RADIO_QUEUE_MAX = 3              # messages waiting their turn; extra ones are lost
CHATTER_MIN = 18.0               # random calls come every CHATTER_MIN to CHATTER_MAX seconds
CHATTER_MAX = 35.0
DAMAGE_CHANCE = 0.10             # chance a friendly packet arrives damaged

# Lines each caller can say, as (shallowest depth, when, text). "when" is "any",
# "light_on", "light_off", or "creature" (something is in sonar range).
# {DEPTH}, {DIST} and {SIDE} are filled in from what is on your screen.
SURFACE_LINES = [
    (0, "any", "SURFACE TO LUMEN. YOU ARE LOOKING GOOD ON OUR SIDE."),
    (0, "any", "THE SEA IS CALM UP HERE. HOW IS IT DOWN THERE?"),
    (100, "any", "DEPTH {DEPTH} M. KEEP AN EYE ON YOUR OXYGEN."),
    (150, "light_off", "YOUR LIGHT IS OFF. IS THAT ON PURPOSE?"),
    (200, "any", "YOUR LIGHT REACHES ABOUT 40 M. SONAR HEARS MUCH FARTHER."),
    (200, "creature", "WE HAVE A CONTACT {DIST} M TO YOUR {SIDE}. PROBABLY HARMLESS."),
    (400, "any", "WE LOST YOUR SIGNAL FOR A MOMENT. ARE YOU STILL THERE?"),
    (600, "any", "NO ONE HAS LOGGED A DIVE THIS DEEP. THIS IS NEW WATER."),
    (900, "any", "YOUR HULL IS RATED FOR 1000 M. WE HOPE YOU KNOW THAT."),
    (1100, "any", "PLEASE COME BACK UP, PILOT."),
]
LANTERN_LINES = [
    (150, "any", "THIS IS LANTERN-7. HAS ANYONE SEEN OUR SURFACE BOAT?"),
    (300, "any", "LANTERN-7 TO ANYONE. WE ARE STILL DOWN HERE. HELLO?"),
    (300, "light_on", "WE SAW YOUR LIGHT. WE THOUGHT IT WAS A RESCUE."),
    (500, "any", "DO NOT TRUST THE QUIET PARTS. WE LEARNED THAT TOO LATE."),
    (600, "creature", "THAT THING {DIST} M {SIDE} OF YOU. WE KNOW IT. IT WATCHES."),
    (800, "any", "LANTERN-7 HERE. SOMETHING IS KNOCKING ON OUR HULL."),
    (1000, "any", "IF YOU CAN READ THIS, DO NOT GO DEEPER. PLEASE."),
]
UNKNOWN_LINES = [
    (300, "any", "I CAN HEAR YOUR ENGINE."),
    (300, "creature", "DO NOT LOOK {SIDE}. NOT YET."),
    (400, "light_on", "THE LIGHT IS LOVELY. KEEP IT ON."),
    (400, "light_off", "WHY DID YOU TURN IT OFF? I WAS WATCHING."),
    (500, "any", "THE SMALL ONES ARE MY EYES."),
    (600, "creature", "THE ONE {DIST} M {SIDE} IS MY EYE. SAY HELLO."),
    (800, "any", "I AM SO MUCH LARGER THAN THEY TOLD YOU."),
    (1000, "any", "{DEPTH} METERS. NOT MUCH FARTHER NOW."),
    (1200, "any", "I AM BELOW YOU."),
]

dive_id = None                   # this dive's ID, made on the first frame

radio_queue = []                 # packets waiting to be shown: (sender, shift, packet)
radio_current = None             # the message on screen: (sender, text)
radio_started = 0.0              # engine.now() when it appeared
radio_fired = []                 # one-time alerts already sent this dive
radio_recent = []                # last few random lines, so they don't repeat
radio_next = 0.0                 # engine.now() of the next random call
radio_contacts = 0               # how many contacts sonar had last frame
radio_last_contact = -100.0
radio_last_dark = -100.0

SCAN_RANGE_M = 40.0              # the scanner identifies creatures this close (meters)
GUIDE_PATH = "field_guide.dat"   # where the set of discovered species is saved

# The field guide: one entry per species, keyed by its three-letter code.
# "low" and "high" are the depths (meters) where that species lives: a creature
# at depth d belongs to a species when low <= d < high.
CATALOG = {
    "JLY": {"name": "Glass Jelly",    "points": 10,  "low": 0,    "high": 150},
    "SQD": {"name": "Lantern Squid",  "points": 20,  "low": 150,  "high": 350},
    "ANG": {"name": "Lure Angler",    "points": 35,  "low": 350,  "high": 600},
    "VIP": {"name": "Viperfish",      "points": 50,  "low": 600,  "high": 900},
    "GUL": {"name": "Gulper Eel",     "points": 80,  "low": 900,  "high": 1200},
    "LEV": {"name": "Leviathan",      "points": 150, "low": 1200, "high": 10000},
}

discovered = None                # the set of species codes found so far, loaded on the first frame
toast_text = ""                  # the "NEW SPECIES" message on screen
toast_until = 0.0                # engine.now() when that message disappears

# --- BEGIN YOUR CODE (Checkpoint 9) -----------------------------------------

def species_for_depth(depth):
    """Return the code of the species that lives at this depth. Every entry
    in CATALOG has a "low" and a "high"; the species whose band holds the
    depth is the one where low <= depth < high. So 100 gives "JLY" and 150
    gives "SQD". Depths are never negative.

    Loop over the dictionary and look at each entry's values. Return the
    key (the code), not the entry.
    """
    return ""


def census(creatures):
    """Count the creatures in `creatures` by species. Return a dictionary
    that maps each species code to how many creatures of that species are
    in the list, like {"JLY": 2, "SQD": 1}. Only species that appear get
    an entry, and an empty list gives an empty dictionary.

    A creature's species comes from its depth (use species_for_depth). A
    key that isn't in the dictionary yet has to be added before it can be
    counted up.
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



# ============ Provided: the radio ===========================================
#  You don't write any of this. It decides who calls and when, scrambles each
#  message, and fades it on and off the screen. It calls your unwrap_transmission
#  and decode_transmission to read every packet.
# =============================================================================

def encode_message(text, shift):
    """The sender's side: scramble text by moving each letter `shift` places
    forward. Your decode_transmission undoes exactly this."""
    scrambled = ""
    for ch in text:
        if ch.isalpha():
            scrambled += ALPHABET[(ALPHABET.find(ch.upper()) + shift) % 26]
        else:
            scrambled += ch
    return scrambled


def send_message(sender, text):
    """Scramble a message, wrap it as a packet, and put it in the queue. A
    friendly packet is sometimes damaged on the way down and loses its end
    marker. The one called UNKNOWN is never damaged."""
    if len(radio_queue) >= RADIO_QUEUE_MAX:
        return
    shift = random.randint(1, 25)
    packet = ">>" + encode_message(text, shift)
    if sender == "UNKNOWN" or random.random() >= DAMAGE_CHANCE:
        packet += "<<"
    radio_queue.append((sender, shift, packet))


def send_once(key, sender, text):
    """Send an alert only the first time it happens this dive."""
    if key not in radio_fired:
        radio_fired.append(key)
        send_message(sender, text)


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


def fill_in(text, sub, creature, distance):
    """Swap {DEPTH}, {DIST} and {SIDE} in a line for the real numbers."""
    text = text.replace("{DEPTH}", str(int(sub.depth)))
    if creature is not None:
        text = text.replace("{DIST}", str(int(distance)))
        if creature[0] < sub.x:
            text = text.replace("{SIDE}", "LEFT")
        else:
            text = text.replace("{SIDE}", "RIGHT")
    return text


def pick_chatter(sub, creature, distance):
    """Choose a random caller and line that fit what is happening right now.
    The deeper you are, the more often it is UNKNOWN. Returns (sender, text),
    or None if nothing fits."""
    unknown_chance = 0.0
    if sub.depth >= 300:
        unknown_chance = min(0.6, 0.2 + (sub.depth - 300) / 1000)
    lantern_chance = 0.0
    if sub.depth >= 150:
        lantern_chance = 0.25
    roll = random.random()
    if roll < unknown_chance:
        sender, pool = "UNKNOWN", UNKNOWN_LINES
    elif roll < unknown_chance + lantern_chance:
        sender, pool = "LANTERN-7", LANTERN_LINES
    else:
        sender, pool = "SURFACE", SURFACE_LINES

    candidates = []
    for min_depth, when, text in pool:
        if sub.depth < min_depth:
            continue
        if when == "light_on" and not sub.light_on:
            continue
        if when == "light_off" and sub.light_on:
            continue
        if when == "creature" and (creature is None or distance > SONAR_RANGE_M):
            continue
        if text not in radio_recent:
            candidates.append(text)
    if len(candidates) == 0:
        return None
    text = random.choice(candidates)
    radio_recent.append(text)
    if len(radio_recent) > 4:
        radio_recent.pop(0)
    return sender, fill_in(text, sub, creature, distance)


def update_radio(sub, creatures, contact_count):
    """Call once a frame. Sends alerts when something happens on screen, sends
    a random call now and then, and moves packets from the queue to the screen."""
    global radio_current, radio_started, radio_next, radio_contacts
    global radio_last_contact, radio_last_dark
    now = engine.now()
    creature, distance = nearest_creature(sub, creatures)

    # things that happen to you
    if now > 2.0 and "start" not in radio_fired:
        name = clean_name(sub.pilot).upper()
        send_once("start", "SURFACE",
                  "SURFACE TO LUMEN. " + dive_id + " IS CLEAR TO DIVE. GOOD LUCK, " + name + ".")
    oxygen = oxygen_state(sub.oxygen)
    if oxygen == "LOW":
        send_once("o2_low", "SURFACE", "OXYGEN IS LOW. HEAD UP WHEN YOU CAN.")
    if oxygen == "CRITICAL":
        send_once("o2_critical", "SURFACE", "OXYGEN IS CRITICAL. GO UP NOW.")
    if hull_status(sub.depth, sub.rated_depth) == "CAUTION":
        send_once("hull", "SURFACE", "YOU ARE PAST YOUR HULL RATING. EVERY SECOND COSTS YOU.")
    if sub.power < 20.0:
        send_once("power", "SURFACE", "BATTERY IS LOW. YOUR LIGHT WILL GO OUT SOON.")
    if distance_to_base(sub) == "IN RANGE":
        send_once("base", "SURFACE", "THE RECHARGE BASE IS RIGHT THERE. DOCK AND REFILL.")

    # things on sonar and in the dark
    if (creature is not None and contact_count > 0 and radio_contacts == 0
            and now - radio_last_contact > 40.0):
        radio_last_contact = now
        send_message("SURFACE", fill_in("SONAR SHOWS A CONTACT {DIST} M TO YOUR {SIDE}.",
                                        sub, creature, distance))
    radio_contacts = contact_count
    if (not sub.light_on and sub.depth > 150.0 and creature is not None
            and distance < 30.0 and now - radio_last_dark > 45.0):
        radio_last_dark = now
        send_message("SURFACE", fill_in("SOMETHING IS {DIST} M {SIDE} OF YOU, AND YOUR LIGHT IS OFF.",
                                        sub, creature, distance))

    # a random call now and then
    if radio_next == 0.0:
        radio_next = now + random.uniform(12.0, 22.0)
    elif now >= radio_next:
        radio_next = now + random.uniform(CHATTER_MIN, CHATTER_MAX)
        call = pick_chatter(sub, creature, distance)
        if call is not None:
            send_message(call[0], call[1])

    # show the next packet once the last message has faded
    if radio_current is not None:
        shown_for = RADIO_FADE_IN + RADIO_HOLD_BASE + RADIO_HOLD_PER_CHAR * len(radio_current[1]) + RADIO_FADE_OUT
        if now - radio_started > shown_for:
            radio_current = None
    if radio_current is None and len(radio_queue) > 0:
        sender, shift, packet = radio_queue.pop(0)
        body = unwrap_transmission(packet)
        if body is None:
            text = "SIGNAL LOST"
        else:
            text = decode_transmission(body, shift)
        radio_current = (sender, text)
        radio_started = now


def draw_radio():
    """Draw the message on screen, fading in, holding, and fading out."""
    if radio_current is None:
        return
    sender, text = radio_current
    age = engine.now() - radio_started
    hold = RADIO_HOLD_BASE + RADIO_HOLD_PER_CHAR * len(text)
    if age < RADIO_FADE_IN:
        fade = age / RADIO_FADE_IN
    elif age < RADIO_FADE_IN + hold:
        fade = 1.0
    else:
        fade = 1.0 - (age - RADIO_FADE_IN - hold) / RADIO_FADE_OUT
    fade = max(0.0, min(1.0, fade))
    if sender == "UNKNOWN" and random.random() < 0.15:
        fade *= random.uniform(0.3, 0.8)          # it flickers
    alpha = int(255 * fade)

    if sender == "UNKNOWN":
        label_color, text_color = (210, 70, 70), (235, 120, 120)
    elif sender == "LANTERN-7":
        label_color, text_color = (230, 190, 90), (225, 205, 150)
    else:
        label_color, text_color = (130, 200, 220), (205, 225, 235)
    if text == "":
        text = "..."
    engine.draw_hud_text("FROM " + sender, (engine.WIDTH // 2, engine.HEIGHT - 86), size=12,
                         anchor="midtop", color=label_color, alpha=alpha)
    engine.draw_hud_text(text, (engine.WIDTH // 2, engine.HEIGHT - 68), size=15,
                         anchor="midtop", color=text_color, alpha=alpha)

# ============ end Provided: the radio =======================================


def frame(sub, screen):
    """The engine calls this ~60 times a second. New this week, and nothing
    to change here."""
    global creatures, dive_id
    global discovered, toast_text, toast_until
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
    if len(found) > 0:
        save_field_guide(discovered)
        entry = CATALOG[found[0]]
        toast_text = "NEW SPECIES: " + entry["name"] + "   +" + str(entry["points"])
        toast_until = engine.now() + 4.0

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

    if dive_id is None:
        dive_number = load_dive_stats()[0] + 1
        dive_id = make_dive_id(clean_name(sub.pilot), dive_number)
    if parse_dive_id(dive_id) is None:
        id_text, id_color = "DIVE ID ERROR", BREACH_COLOR
    else:
        id_text, id_color = "DIVE " + dive_id, (150, 165, 178)
    engine.draw_hud_text(id_text, (engine.WIDTH - 16, 34), size=13,
                         anchor="topright", color=id_color)

    update_radio(sub, creatures, len(contacts))
    draw_radio()

    counts = census(creatures)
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
    if engine.now() < toast_until:
        engine.draw_hud_text(toast_text, (engine.WIDTH // 2, 156), size=18,
                             anchor="midtop", color=(240, 200, 100))

    handle_controls(sub)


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
