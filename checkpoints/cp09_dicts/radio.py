"""
radio.py - the sub's radio. Provided: you don't edit this file.

main.py decides WHEN something is worth saying (a contact on sonar, thin
air, ...) and hands radio.py the words. radio.py does the rest: it scrambles
each message, wraps it in a packet, keeps a queue, and fades the message on
and off the screen. The two steps in the middle belong to YOU: main.py runs
each packet through your unwrap_transmission and decode_transmission before
the message is shown.

    radio.send(sender, text)          scramble a message and queue it
    radio.send_once(key, sender, text)    ...but only the first time for this key
    radio.send_every(key, seconds, sender, text)   ...at most once per `seconds`
    radio.alert(key, condition, sender, text, cooldown)   send whenever `condition`
                                      turns True, again each time it comes back
    radio.sent(key)                   has send_once already sent this key?
    radio.rising(key, condition)      True on the frame `condition` turns True
    radio.chatter(depth, light_on, distance, side)   an occasional random call
    radio.next_packet()               the next packet to read, or None
    radio.show(sender, text)          put a decoded message on screen
    radio.draw()                      call every frame; draws and fades it
"""

import random

import engine

if engine.ENGINE_VERSION < "1.2":
    raise SystemExit("This checkpoint needs the engine.py that came with it (version 1.2 or newer). "
                     "Download engine.py again and replace yours.")

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# A message fades in, stays for a while, and fades out.
FADE_IN = 1.2                    # seconds to fade in
HOLD_BASE = 3.0                  # seconds it stays, plus a little more for each character
HOLD_PER_CHAR = 0.07
FADE_OUT = 1.8                   # seconds to fade out
QUEUE_MAX = 3                    # messages waiting their turn; extra ones are lost
CHATTER_MIN = 35.0               # random calls come every CHATTER_MIN to CHATTER_MAX seconds
CHATTER_MAX = 70.0
DAMAGE_CHANCE = 0.10             # chance a friendly packet arrives damaged

# What each caller can say, as (shallowest depth, when, text). "when" is "any",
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

# The radio's memory. Everything lives here so main.py doesn't need globals.
_queue = []                      # packets waiting to be read: (sender, shift, packet)
_current = None                  # the message on screen: (sender, text)
_started = 0.0                   # engine.now() when it appeared
_sent_keys = []                  # keys send_once has already used
_last_sent = {}                  # key -> engine.now() of the last send_every
_last_flag = {}                  # key -> last value given to rising()
_recent = []                     # the last few random lines, so they don't repeat
_next_chatter = 0.0              # engine.now() of the next random call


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


def send(sender, text, urgent=False):
    """Scramble a message, wrap it as a packet, and queue it. A friendly packet
    is sometimes damaged on the way down and loses its end marker. UNKNOWN is
    never damaged. If the queue is full the message is lost, unless it is
    `urgent`: an urgent message goes to the front and bumps the newest one.
    Returns True if the message was queued."""
    shift = random.randint(1, 25)
    packet = ">>" + encode_message(text, shift)
    if sender == "UNKNOWN" or random.random() >= DAMAGE_CHANCE:
        packet += "<<"
    if urgent:
        _queue.insert(0, (sender, shift, packet))
        del _queue[QUEUE_MAX:]
        return True
    if len(_queue) >= QUEUE_MAX:
        return False
    _queue.append((sender, shift, packet))
    return True


def sent(key):
    """True if send_once has already sent this key."""
    return key in _sent_keys


def send_once(key, sender, text):
    """Send a message only the first time this key is used."""
    if not sent(key) and send(sender, text):
        _sent_keys.append(key)


def send_every(key, seconds, sender, text, urgent=False):
    """Send a message, but no more than once every `seconds` for this key. A
    message that is lost because the queue was full doesn't use up the wait."""
    now = engine.now()
    if key not in _last_sent or now - _last_sent[key] >= seconds:
        if send(sender, text, urgent):
            _last_sent[key] = now


def rising(key, condition):
    """True on the one frame that `condition` changes from False to True."""
    was = _last_flag.get(key, False)
    _last_flag[key] = condition
    return condition and not was


def alert(key, condition, sender, text, cooldown=30.0):
    """Send a warning each time `condition` turns True, however often that
    happens: low oxygen, a recharge at the base, low oxygen again later, and
    you hear about it again. `cooldown` stops it repeating too quickly if the
    value flickers back and forth around its limit. A warning is urgent, so
    it is never lost to a full queue. Call it every frame."""
    if rising(key, condition):
        send_every(key, cooldown, sender, text, urgent=True)


def _fill_in(text, depth, distance, side):
    text = text.replace("{DEPTH}", str(int(depth)))
    if distance is not None:
        text = text.replace("{DIST}", str(int(distance)))
        text = text.replace("{SIDE}", side)
    return text


def chatter(depth, light_on, distance, side):
    """Call once a frame. Every so often, picks a random caller and line that
    fit what is happening and sends it. The deeper you are, the more often
    it is UNKNOWN. `distance` and `side` describe the nearest creature in
    sonar range (distance is None if there isn't one)."""
    global _next_chatter
    now = engine.now()
    if _next_chatter == 0.0:
        _next_chatter = now + random.uniform(25.0, 40.0)
        return
    if now < _next_chatter:
        return
    _next_chatter = now + random.uniform(CHATTER_MIN, CHATTER_MAX)
    if len(_queue) > 0 or _current is not None:
        return                                    # the radio is busy; skip this one

    unknown_chance = 0.0
    if depth >= 300:
        unknown_chance = min(0.7, 0.3 + (depth - 300) / 800)
    lantern_chance = 0.0
    if depth >= 150:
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
        if depth < min_depth:
            continue
        if when == "light_on" and not light_on:
            continue
        if when == "light_off" and light_on:
            continue
        if when == "creature" and distance is None:
            continue
        if text not in _recent:
            candidates.append(text)
    if len(candidates) == 0:
        return
    text = random.choice(candidates)
    _recent.append(text)
    if len(_recent) > 4:
        _recent.pop(0)
    send(sender, _fill_in(text, depth, distance, side))


def next_packet():
    """The next packet to read, as (sender, shift, packet), or None. It waits
    until the message on screen has faded away."""
    global _current
    if _current is not None:
        shown_for = FADE_IN + HOLD_BASE + HOLD_PER_CHAR * len(_current[1]) + FADE_OUT
        if engine.now() - _started > shown_for:
            _current = None
    if _current is None and len(_queue) > 0:
        return _queue.pop(0)
    return None


def show(sender, text):
    """Put a decoded message on screen. It fades in, stays, and fades out."""
    global _current, _started
    _current = (sender, text)
    _started = engine.now()
    _play_sound(sender, text)


def _play_sound(sender, text):
    """A quiet sound when a message arrives. Friendly calls are a soft, low
    two-note chord. UNKNOWN is a low, uneasy warble: two tones a hair apart
    that beat against each other."""
    if text == "SIGNAL LOST":
        engine.play_tone(196, 450, 0.10, fade_ms=120)
        engine.play_tone(208, 450, 0.10, fade_ms=120)
    elif sender == "UNKNOWN":
        engine.play_tone(150, 1400, 0.16, fade_ms=350)
        engine.play_tone(158, 1400, 0.16, fade_ms=350)
    elif sender == "LANTERN-7":
        engine.play_tone(311, 800, 0.10, fade_ms=200)
        engine.play_tone(370, 800, 0.10, fade_ms=200)
    else:
        engine.play_tone(262, 900, 0.10, fade_ms=250)
        engine.play_tone(330, 900, 0.10, fade_ms=250)


def draw():
    """Call every frame. Draws the message on screen, fading it in and out."""
    if _current is None:
        return
    sender, text = _current
    age = engine.now() - _started
    hold = HOLD_BASE + HOLD_PER_CHAR * len(text)
    if age < FADE_IN:
        fade = age / FADE_IN
    elif age < FADE_IN + hold:
        fade = 1.0
    else:
        fade = 1.0 - (age - FADE_IN - hold) / FADE_OUT
    fade = max(0.0, min(1.0, fade))
    if sender == "UNKNOWN" and random.random() < 0.15:
        fade *= random.uniform(0.3, 0.8)          # it flickers
    alpha = int(255 * fade)

    if sender == "UNKNOWN":
        # the edges of the screen flicker red while it speaks
        flicker = random.uniform(0.25, 1.0)
        if age < 0.4:
            flicker = 1.0
        engine.draw_vignette((200, 20, 20), 160 * fade * flicker)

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
