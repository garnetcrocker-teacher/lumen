# Checkpoint 8: Dive IDs and Transmissions

**Module 8: More About Strings**
**Concepts:** indexing and slicing (including from the end), looping over a string, building a new string, testing methods (`isalpha`, `isupper`, `isdigit`), `startswith` and `endswith`, `split`, f-string number formatting

---

## The story so far

Two things change in this checkpoint, and both are about text.

Every dive now gets an **ID** like `NR-0007`: the pilot's initials, a hyphen, and the dive number padded to four digits. Pilots type their names every which way (`  nova   RAE `), so the game tidies the name first. The ID shows at the top right of the screen. It turns red and says `DIVE ID ERROR` if your functions have mistakes and can't read back what they built.

The sub also has a **radio**. Messages arrive as coded packets like `>>KHOOR<<`, where the letters are scrambled by shifting each one along the alphabet. You take the packet markers off, then shift every letter back. The message fades onto the bottom of the screen, stays a while, and fades away. Who calls and why depends on what is happening to you: a contact on sonar, your light going out, thin air, how deep you are, or just a call out of nowhere. If a message looks like nonsense, your decoder function isn't correct yet. Some packets arrive damaged and show `SIGNAL LOST`. And not everyone down here is friendly, so pay attention to who is calling.

The `def` lines are given again in this checkpoint, same as usual.

---

## What to do

Open `main.py`. Fill in the bodies of the five functions between `BEGIN YOUR CODE (Checkpoint 8)` and `END YOUR CODE`. Don't change any `def` line or the constants above them.

> `frame()` is provided. On the first frame it builds the dive ID with your `clean_name`, `make_dive_id`, and `parse_dive_id`. A new file, `radio.py`, runs the radio itself (queueing, scrambling, and the fade). Don't edit it. `main.py` decides when something is worth a call, and `frame()` sends every packet through your `unwrap_transmission` and `decode_transmission` before it is shown. You don't need to add any calls yourself.
>
> Below `frame()` is a **Checkpoint 7 (carried over)** section with reference versions of the last checkpoint's six functions, then Checkpoints 6, 5, 4, 3, and 2 the same way. If you did those checkpoints, paste your own versions in over the references.

### 1. `clean_name(raw)`: returns a string

Tidies a pilot name typed any which way. Remove the spaces at both ends, squeeze every run of spaces or tabs between words down to one space, and capitalize each word: first letter upper case, the rest lower case.

`"  nova   RAE "` becomes `"Nova Rae"`. An empty or all-space name returns `"Unknown"`.

### 2. `make_dive_id(name, number)`: returns a string

Builds the dive ID from a clean name and an int. The ID is the first letter of every word in the name, in upper case, then a hyphen, then the number padded with zeros to four digits.

`("Nova Rae", 7)` gives `"NR-0007"`. `("Kai", 42)` gives `"K-0042"`.

### 3. `parse_dive_id(dive_id)`: returns a tuple or `None`

Reads an ID back apart. Returns `(initials, number)`, where the initials are a string and the number is an **int**: `"NR-0007"` gives `("NR", 7)`.

A valid ID is one or more upper case letters, a hyphen, and exactly four digits. Anything else returns `None`: no hyphen, the wrong number of digits, lower case or non-letter initials, an empty string.

### 4. `unwrap_transmission(packet)`: returns a string or `None`

Takes the markers off a radio packet. A good packet starts with `>>` and ends with `<<`, and the message is everything between them: `">>KHOOR<<"` gives `"KHOOR"`. Keep the message exactly as it is, even if it has more `<` or `>` characters in it.

A packet that doesn't start with `>>` or doesn't end with `<<` was damaged. Return `None`.

### 5. `decode_transmission(message, shift)`: returns a string

Unscrambles a message. The sender moved every letter forward along the alphabet by `shift` places (0 to 25), wrapping from `Z` back to `A`. Move each letter back by `shift` to undo it. With a shift of 3, `"KHOOR"` becomes `"HELLO"` and `"ABC"` becomes `"XYZ"`.

Keep each letter's case. Anything that isn't a letter (spaces, digits, punctuation) stays as it is.

---

## Try it

Run `python main.py` and enter a messy name like `  nova   RAE `. The engine's own **PILOT** line still shows the name as typed, but the dive ID below it should read `NR-` followed by the next dive number. A couple of seconds into the dive the surface calls and addresses you by the name and ID your functions built. Keep diving and watch for more: a sonar contact, a message when you turn the light off deep down, oxygen warnings, and random chatter. Not every message comes from the surface. A chime tells you a message has arrived. Each one should read as a sentence as it fades in and out. Someone who is not friendly makes the edges of the screen flicker red. If it is gibberish, work on `decode_transmission`. A packet that shows `SIGNAL LOST` was damaged, which means `unwrap_transmission` returned `None`.

---

## Done when

`python check.py` prints **23 / 23** (100 points). It checks:

- `clean_name()` fixes spacing and capitals, handles one-word names, and returns `"Unknown"` for a blank name
- `make_dive_id()` builds initials, a hyphen, and a zero-padded number
- `parse_dive_id()` returns `(initials, int)`, rejects badly shaped IDs, and reads back what `make_dive_id()` built
- `unwrap_transmission()` returns the text between the markers and `None` for a damaged packet
- `decode_transmission()` shifts letters back, wraps around the alphabet, keeps case, and leaves other characters alone
- `unwrap_transmission()` and `decode_transmission()` together read the packets `radio.py` really sends, at every shift

Submit `main.py` to Canvas. `check.py` runs the same checks the grader uses.

---

## Hints

- A string can't be changed in place. To change one, build a new string, usually by starting from `""` and adding to it in a loop.
- `text.split()` with nothing in the parentheses splits at any run of whitespace and drops the empty pieces at the ends.
- `word[0]` is a word's first character. `word[1:]` is everything after it.
- Negative indexes count from the end: `text[-1]` is the last character. Slices accept negative numbers too, which is handy when the part you want sits at the end of the string.
- `.upper()` and `.lower()` change case. `.isalpha()`, `.isupper()`, `.islower()`, and `.isdigit()` test what a string is made of.
- One test method may not be enough. `"N1".isupper()` is `True`, because it only looks at the letters. Think about which tests an ID has to pass.
- `.startswith(x)` and `.endswith(x)` return `True` or `False`.
- An f-string can zero-pad an int to a width, the same way `:.2f` formats a decimal. Use `:04d`, which pads with zeros to a minimum width of 4 and treats the value as a decimal (base 10) integer.
- `ALPHABET.find(letter)` gives a letter's position in the alphabet string. `%` wraps a position that falls off either end.
- A good order: `unwrap_transmission` and `make_dive_id` are the quickest, then `clean_name`, then `decode_transmission` and `parse_dive_id`, which take the most thought.
- Write one function and run `python check.py` before starting the next. The game shows your progress too: a working `decode_transmission` turns the gibberish at the bottom into a sentence.

## If you are stuck or joining late

The carried-over sections at the bottom of `main.py` already have working versions of Checkpoints 2 through 7, so you don't need those files. Do the `SETUP.md` setup if you haven't, then write the five functions here. If you did the earlier checkpoints, swap your own code into those sections.
