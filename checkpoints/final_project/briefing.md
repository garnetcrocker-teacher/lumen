# LUMEN Final Project - Your Own Feature

**Concepts:** everything you have learned: input and output, decisions, loops, functions, files, lists, strings, dictionaries, classes, and inheritance

> **This briefing is long, and that is on purpose.** Most of it is ideas, a list of tools the game gives you, and a guide to the video. The assignment itself is simple to state: **add something of your own that clearly changes how the game plays, then explain it in a video that makes it obvious you understand your work.** Skim the headings first, and come back to the details when you need them.

> **`check.py` does not grade this project.** In the checkpoints, a passing `check.py` meant you earned the points. Not this time. For the final project, `check.py` only plays your game on its own for a short while and tells you if it crashes. Passing it earns nothing by itself. Your grade comes from the feature you built and the video where you explain it.

---

## What this project is

You have spent the semester building the LUMEN submarine game one checkpoint at a time. For the final project, you make it yours. You add **something of your own** to the game, and then you record a short video where you show it working and explain how and why your code works.

The feature does not have to be enormous. It does have to be **significant and noticeable**: it should clearly change how the game plays, so that someone who plays for a minute can tell it is there. It has to be more than editing a few existing lines.

The video is a required part of the project. It is how you show me that you understand what you built. **A feature that works but that you cannot explain earns very little credit.** A smaller feature that you understand and explain well earns a lot.

This is solo work. You can talk with classmates, but you write your own code, and you may not use artificial intelligence (AI) tools to write it. See "Help and honesty" below.

---

## What to do

1. **Pick an idea.** Look at the ideas below, or come up with your own. Choose something you would enjoy seeing in the game and that you can actually build. If you want to be sure your idea is a good size, send me a two-sentence description of it before you start.
2. **Start from the provided `main.py`.** It is the whole game with every checkpoint already working, so you can begin right away. You can also paste your own checkpoint code over the reference versions if you like. Either is fine.
3. **Build it in small steps.** Get the smallest version working first, run the game, then add to it.
4. **Play your own game.** Run it, dive, and try your feature the way a player would. Use `python check.py` too, to catch crashes you did not trigger yourself.
5. **Record your video** (see "The video" below).
6. **Submit** your files and your video.

---

## You can change anything

**You are allowed to edit anything: `main.py`, `engine.py`, and `radio.py`.** Add code wherever it belongs. You do not need to mark or label your changes. I will compare your files to the originals to see what you did.

That includes changing **constants and numbers**. If you like the game better with different settings, change them. If your feature needs different settings to be fun, change those too. Here is a real example: the Leviathan lives below 1,200 m, and the hull takes damage below 1,000 m, so a sub that dives that deep dies in about 15 to 25 seconds. Anything you build around the Leviathan is hard to enjoy until you fix that. You could raise `sub.rated_depth` (how deep the hull is built for), or lower the damage rate in `engine.py`, or give the sub a stronger hull to start with. That is a good, legitimate change.

Two things to remember:

- **Changing numbers is allowed, but it is not the feature by itself.** The project needs something new that you added: new code that makes the game play differently. Retuning is how you make that new thing work well.
- **Tell me about it in the video.** If you changed constants or edited `engine.py` or `radio.py`, explain what you changed and why. That counts as part of your work.

If you edit `engine.py` or `radio.py`, **submit those files too**, along with `main.py`.

---

## You can reuse what you already have

You do not have to write everything from scratch. **You can use, copy, and imitate any code you have already been given**: the game's existing classes and functions, your own checkpoints, examples from the book and the lectures, and the reference code in `main.py`. If something already exists that does most of what you need, use it. For example, a new kind of creature can be modeled on `Jellyfish` or `Leviathan`, a new object that floats in the water can be modeled on `Creature`, and a new dashboard readout can copy the lines of an existing one. Reusing and adapting code is how real programmers work.

There is one condition: **whatever you reuse, you must understand it and be able to explain how it works in your video.**

---

## What counts as a real feature

Your project needs all of these:

- **Something of your own that you added.** New code that you wrote, not only changed numbers.
- **Significant and noticeable.** It clearly changes how the game plays. A player should be able to tell within a minute that the game is different. There is **no strict requirement for the number of lines of code**. What matters is that the feature is significant and noticeable, not how long it is.
- **Course ideas used for a reason.** Your new code should use at least two distinct major topics from the course, for example classes, inheritance, lists, dictionaries or sets, files, strings, or functions with parameters and return values. They need to be two different topics, not the same one twice. Use them because the feature needs them.
- **It does not break the game.** The game still starts and runs, with your feature in it.

A small idea done well is a great project. A big idea that you cannot explain is not.

---

## Ideas

**These are general, random ideas to get you thinking about what is possible.** Many of them are fairly involved, and you do not need to build one exactly as described. A cut-down version of an idea, or a simpler idea of your own, is perfectly fine as long as it clearly changes how the game plays. Pick one, mix a few, or invent your own, and choose something you can actually accomplish. The line counts below are only rough guides, and there is no required number of lines. **A smaller idea that works, that you can see in the game, and that you explain well can earn full credit.**

### Smaller (about 30 to 50 lines)

- **Leviathan bite.** The Leviathan from Checkpoint 11 is only scary on the screen. Make it dangerous: when it gets close to the sub, it damages the hull, with a short cooldown between bites, a warning, and a radio message. You will probably want to make the deep water survivable first (see "You can change anything"). *Uses:* inheritance, decisions, timers.
- **Bestiary screen.** Press `TAB` to show a panel listing every species in the field guide: its name, its points, the depths it lives at, and whether you have found it yet. *Uses:* dictionaries, loops, strings.
- **Ocean current.** In one depth band, a current pushes the sub sideways, back and forth over time. Show a warning and an arrow on the dashboard. *Uses:* functions, math, decisions.
- **Dive report.** When the dive ends, write a report to a text file: how deep you went, how long you lasted, which species you found, and a grade for the dive. *Uses:* files, strings, decisions, lists.
- **New creature.** Write a new subclass of `Creature` with its own behavior, for example a squid that darts away when your light is on, or a fish that puffs up when the sub gets close. Add it to `make_creature`. *Uses:* inheritance, overriding.
- **Collectibles.** Oxygen bubbles, power cells, or treasure drift through the water. Fly into one to collect it. *Uses:* classes, lists, distance math.

### Medium (about 50 to 100 lines)

- **Upgrade shop.** Spend your guide value on upgrades: a stronger hull rating, a wider light, more oxygen, a longer-range sonar. Open the shop with `E`, move with `W` and `S`, and buy with `SPACE`. With a better hull you can survive long enough to meet the Leviathan. *Uses:* a dictionary of upgrades, functions, state that lasts between frames.
- **Photo mode.** Press `SPACE` to photograph the nearest creature that is in your light. Rare species score more. Keep a photo log and show it on the screen. *Uses:* dictionaries, files, string formatting.
- **Missions.** Give the pilot a list of random missions, such as "find a Gulper Eel", "reach 800 m", or "hold still for 10 seconds". Track progress, give a banner and points when one is done, and then give a new one. *Uses:* a list of dictionaries, functions, loops.
- **Wrecks with stories.** Hide a few shipwrecks at set depths, stored in a list in `main.py`. Sonar finds them, and scanning one shows a short story about it. *Uses:* a list of dictionaries, a class, strings.
- **Achievements.** A dictionary of achievements, each with a rule (reach 500 m, find three species, hold still for 20 seconds). Show a banner when one unlocks and remember them in a file. *Uses:* dictionaries, functions, files.
- **Sonar noise.** Change the Leviathan so it hunts the sub's *noise* (moving fast) as well as its light. Holding still makes you safe. *Uses:* inheritance, decisions, comparing values over time.

### Bigger (100 lines or more)

- **Decoy flare.** Press `E` to drop a flare that glows and slowly sinks. A Leviathan chases the nearest light, whether it is the sub or a flare, so a flare can pull it away from you. You have only a few flares. *Uses:* a new class, a list of objects, changing an existing method.
- **Events.** Random events happen during a dive: a bloom of glowing plankton, a storm of marine snow, a school of fish. Each event has a timer and changes something in the game for a while. *Uses:* classes or functions, timers, lists.
- **Your own idea.** If you have something else in mind, tell me your idea. If it is a good size, you can build it.

---

## The toolbox: what the game gives you

You do not need to memorize any of this. Look things up here when you need them.

**The screen and the layers.** The window is 960 pixels wide and 600 tall. The sub stays at the same spot on the screen, at about `(480, 252)`, and the world scrolls past it. There are two layers:

- **The world layer.** Things you draw with `engine.draw_text`, `engine.draw_glow`, `engine.draw_ring`, and `engine.draw_creature` are part of the ocean. The darkness hides them unless they are inside your light. This is why creatures and objects vanish when they are out of the light.
- **The dashboard layer.** Text drawn with `engine.draw_hud_text` (HUD stands for heads-up display) stays visible no matter how dark it is. Use it for readouts, menus, and warnings.

**Free space on the dashboard.** The top center and the left column down to about `y = 292` are already used. You can use the left column from about `y = 310` down to `y = 560`, and the right side from `y = 60` down to `y = 560`, except for the depth marker near `y = 250`.

**Drawing:**

- `engine.draw_hud_text(text, pos, size=16, color=..., anchor="topleft", alpha=255)` draws dashboard text. `anchor` can be `"topleft"`, `"midtop"`, `"topright"`, `"center"`, and so on.
- `engine.draw_text(screen, text, pos, ...)` is the same, but in the world layer.
- `engine.draw_glow(screen, pos, radius, color)` draws a soft glow. It adds six layers of the color on top of each other, so use a very dim color or you will get a solid ball.
- `engine.draw_ring(screen, pos, radius, color, width)` draws a circle outline.
- `engine.draw_vignette(color, alpha)` tints the edges of the screen, like a warning light.
- `engine.world_x_to_screen(sub, x)` and `engine.world_y_to_screen(sub, depth)` turn a world position into a screen position. Every world object needs these to know where to draw.
- `engine.play_tone(frequency, milliseconds)` plays a beep.

**Keys:** `engine.key_down("E")` is `True` while the key is held. `engine.key_pressed("E")` is `True` only on the frame it is first pressed. Use `key_pressed` for things like "buy" or "drop a flare". The keys the game knows are `UP DOWN LEFT RIGHT SPACE W A S D L E TAB`. The arrow keys and `L` are already used. The others are free. If you want a key that is not on the list, you can add it to the `_KEYMAP` dictionary in `engine.py`, and then you will need to submit your `engine.py`.

**Time:** `engine.dt()` is the number of seconds since the last frame (a small number like `0.016`). `engine.now()` is the running time in seconds. Use these for timers and cooldowns.

**The submarine** (`sub`). You can read these and change them: `sub.depth`, `sub.x`, `sub.oxygen`, `sub.power`, `sub.hull`, `sub.light_on`, `sub.light_radius`, `sub.rated_depth` (how deep the hull is built for), `sub.ballast`, `sub.dive_rate`, `sub.rise_rate`, `sub.drift_speed`, and `sub.alive`.

**The game** (`game`, an object of the `Game` class). `game.creatures` is the list of creatures. `game.sonar` is the sonar. `game.discovered` is the set of species found. `game.add_banner(text)` shows a message across the top of the screen. If your feature needs to remember something between frames, add an attribute in `Game.__init__`.

**Useful functions already in the file:** `collection_score(discovered)` gives the guide value. `species_for(depth, speed)` gives a creature's species code. `format_distance(meters)` makes text like `"850 m"` or `"1.2 km"`. The `CATALOG` dictionary holds every species. `distance_of(sub, creature)` gives a distance.

**The radio:** `radio.send_once(key, sender, text)` sends a message from `sender` one time. `radio.send_every(key, seconds, sender, text)` repeats it at most once per `seconds`.

**Where to hook your code in.** `frame(sub, screen)` runs about 60 times a second. Updating, drawing, and reading keys all happen there. Most features add a few lines to `frame()` that call functions you wrote somewhere above it.

---

## The video

The video is worth **half** of your grade, and it is the only way I can see that you understand your work. **I will not have time to ask you follow-up questions, so the video has to stand on its own.** If it does not make it clear that you understand your work and can explain it as if it is entirely your own, **you will lose points**, no matter how well the game works.

The video should be **at least 5 minutes**, with your voice and a recording of your screen. **Every time given below is a minimum.** Longer is completely fine. Make the video as long as you need to make it abundantly clear that you know what you are talking about. A camera is optional.

Plan these parts:

1. **Introduction (at least 20 seconds).** Say your name, the name of your feature, and what it does in one sentence.
2. **Demo (at least 1 minute).** Run the game and show the feature working. Before you do something, say what you expect to happen, then do it.
3. **Code walkthrough (at least 2 minutes, and usually much more).** Open your code and scroll through **everything you added or changed**. For each new class, function, and loop, explain:
   - what it does, in plain words,
   - how it works, line by line for the important lines,
   - **why** you wrote it that way (why a list and not a dictionary, why a class and not a function),
   - where it connects to the rest of the game (which existing function or class calls your code, and where).

   Pick one moment in your feature and trace it with real numbers: "the sub is at depth 400, so this line gives..., then this happens...". If you changed constants or edited `engine.py` or `radio.py`, say what you changed and why.
4. **Change something live (at least 1 minute).** Change one thing in your code **on camera**, such as a number, a condition, or what happens when something is true. Say what you think will happen, then run the game and show the result. The change has to alter how the feature behaves, not just a color or a word.
5. **A problem you hit (at least 30 seconds).** Describe one thing that went wrong while you built it: an error message, a wrong result, a bug. Say how you figured out the cause and how you fixed it. If everything worked the first time, break something on purpose, show the error, and explain what it means.
6. **What you would add next (at least 30 seconds).** Say one thing you would add and which classes or functions you would use.

**Tips for a good video:**

- Talk about your own code. Do not read a script word for word.
- Make the text on your screen big enough to read. Zoom the editor in. In Visual Studio Code on Windows, hold `Ctrl` and press `+` to make the text bigger, and hold `Ctrl` and press `-` to make it smaller.
- Slow down when you explain a hard part.
- It is fine to stumble or start a sentence again. A clear explanation matters more than a polished one.
- Record in one go, or in a few pieces, whichever is easier.

**How to record.** Use whatever you like, but it must be a real **screen recording** made on your computer. A phone filming your screen is not acceptable. Your voice and the text on the screen must be clear enough that I can follow every word. Record a short test first and play it back before you record the whole thing.

### Help and honesty

This project is meant to be something you can actually accomplish on your own, so choose an idea at your level.

**Do not use artificial intelligence (AI) tools to write or suggest code for this project.** That includes chatbots and code assistants. All the code you submit must be your own.

You are welcome, and even encouraged, to talk with your classmates: share ideas, explain things to each other, and help each other get unstuck. The project itself is still solo. Everyone builds and submits their own, the requirements are the same for everyone, and you write your own code. Do not copy a classmate's code.

You can also use your book, the lectures, the checkpoints, and internet searches to look things up and learn how something in Python works. The code you write is still yours: you can reuse and adapt code you were given (see "You can reuse what you already have"), but do not blindly paste in code you found online. If anything helped you with a specific part of your project, such as a classmate, a tutor, or a website that gave you an idea or showed you a technique, say so in the video: what it was, what it helped with, and what you learned from it. Then explain that part in your own words.

Whatever the source of an idea, you must be able to explain every line of your feature as if you wrote it, because you did. If you cannot, you cannot earn the video points for that part. Remember that I will not have time to ask follow-up questions. The video has to do all of the explaining.

---

## How to submit

Submit these in the Canvas assignment:

- **`main.py`**, your finished game.
- **`engine.py` and `radio.py`, only if you changed them.** If you did not change them, leave them out.
- **Your video.** Upload the video file together with your code if it is small enough. If the file is too big, upload it to Canvas Studio, OneDrive, or YouTube (as unlisted), and paste the link in the comment box on the submission page. Make sure the link opens without asking for a login.

---

## How you are graded

| Part | Points |
|---|---|
| **Significant and noticeable.** You added something of your own that clearly changes how the game plays. | 25 |
| **It works.** It does what you say it does, and the game runs without crashing. | 15 |
| **Course ideas.** Your new code uses at least two distinct major topics from the course for a reason, and it is more than retuned numbers. | 10 |
| **Video: explaining the code.** You explain what each part does, how it works, and why, and you connect it to the rest of the game, in a way that makes it clear you understand your work and could have written it. | 30 |
| **Video: live change and problem.** You change something on camera and predict the result, and you describe a real problem and how you solved it. | 15 |
| **Video: delivery.** It is a real screen recording of at least 5 minutes, the audio is clear, the screen is readable, and it includes the demo. | 5 |
| **Total** | **100** |

---

## About `check.py`

Run:

```
python check.py
```

**This is not a grade, and passing it does not earn you any points.** It is only there to help you find crashes before I do.

What it does: it plays your game with no window. It dives to four depths, turns the light on and off, drifts sideways, and presses every key the game knows, over and over. If your game crashes behind a key press or at a certain depth, it tells you where.

What it does not do: it cannot tell whether your feature is noticeable, whether it is interesting, or whether you understand it. A game can pass `check.py` and still earn very few points. Play your own game, too.

## If you get stuck

- Build the smallest version first, and run the game after every few lines.
- Read the error message from the bottom up. The last line says what went wrong, and the line above it says where.
- Use `print` to see what a value is while the game runs.
- If your feature is too big, cut it down to the part that works. A smaller feature that works is better than a big one that does not.
- Ask early. Send me the error message and the few lines around it.

---

## Extra credit

If I judge that your project goes above and beyond the requirements, and your video makes it clear that the work is well explained and a product of your own effort, I will grant extra credit. The exact amount is based on my judgment.
