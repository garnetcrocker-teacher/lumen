# LUMEN Midterm Project: Your Own Feature

**Concepts:** everything through Module 7: input and output, decisions, loops, functions, files and exceptions, lists, and tuples

> **This briefing is long, and that is on purpose.** Most of it is the rules, a list of ideas, a list of tools the game gives you, and a guide to the video. The assignment itself is simple to state: **add something of your own that runs while the sub is diving and clearly changes how the game plays, then record a video that explains all of your code.** Skim the headings first, and come back to the details when you need them.

> **`check.py` does not grade this project.** In the checkpoints, a passing `check.py` meant you earned the points. Not this time. For the midterm project, `check.py` only plays your game on its own for a short while and tells you if it crashes. Passing it earns nothing by itself. Your grade comes from the feature you built and the video where you explain it.

> **This is practice for the Final Project.** The final project works the same way, with a bigger feature and a longer video. Use this one to learn how the project and the video work.

---

## What this project is

You have spent the first part of the semester building the LUMEN submarine game one checkpoint at a time. Now you make it yours. You add **something of your own** to the game, and then you record a video where you show it working and explain how and why every part of your code works.

The feature has to be **significant and noticeable**. It has to run while the sub is diving, it has to clearly change how the game plays, and it has to be a real amount of code. The rules are in "What counts as a real feature" below. Please read that section carefully.

The video is a required part of the project. It is how you show me that you understand what you built. **A feature that works but that you cannot explain earns very little credit.** A smaller feature that you understand and explain well earns a lot.

This is solo work. You can talk with classmates, but you write your own code, and you may not use artificial intelligence (AI) tools to write it. See "Help and honesty" below.

---

## What to do

1. **Pick an idea.** Look at the ideas below, or come up with your own. Choose something you would enjoy seeing in the game and that you can actually build.
2. **Start from the provided `main.py`.** It is the game as it stands after Checkpoint 7, with every checkpoint so far already working, so you can begin right away. You can also paste your own checkpoint code over the reference versions if you like. Either is fine.
3. **Build it in small steps.** Get the smallest version working first, run the game, then add to it.
4. **Play your own game.** Run it, dive, and try your feature the way a player would. Use `python check.py` too, to catch crashes you did not trigger yourself.
5. **Record your video** (see "The video" below).
6. **Submit** your files and your video.

---

## What counts as a real feature

Your project has to meet **all** of these rules.

### 1. It is something of your own that you added

New code that you wrote or adapted. Changing numbers is not enough on its own (see "You can change anything" below).

### 2. It runs inside the game and changes how the game plays

The feature has to happen **while the sub is diving**, in the running game, and it has to change what happens during the dive. For example, it can change the sub, the creatures, the water, the oxygen or power or hull, or the controls.

These **do not count** as the feature:

- A menu, title screen, or set of questions before the dive starts.
- A report or screen that appears after the dive ends.
- A separate window or popup, such as a `tkinter` window or a message box. These freeze the game, so do not use them.
- A mini game that is not the dive.
- Something that only changes how the game looks or reads, such as new colors, new wording, or a new readout that does nothing to the play.
- Retuned numbers by themselves.

A question before the dive or a report after it is fine as an **extra**, as long as the main feature changes the dive itself. If a player cannot tell within a minute of diving that your feature is there, it is not noticeable enough.

### 3. It is a real amount of code

Your new code should be **at least about 35 lines**. Count only lines of code that you wrote or changed. Blank lines, comments, and docstrings do not count. Lines you copy from somewhere else in the file without changing them do not count either, but lines you copy and then adapt do. Do not pad your project with extra lines to reach the number, and do not squeeze several statements onto one line to get under it. The 35 line minimum is a floor, not a target. A feature at the minimum has to be very well explained to earn full credit.

### 4. It uses two different major ideas from this list

Your new code has to use **at least two different** of the following. Each one has to be a real part of how your feature works. If you could delete it and the feature would work the same, it does not count.

- **Functions with parameters and return values.** At least two functions that you wrote, each taking parameters and returning a value that the game then uses.
- **A list or tuple of several items that changes while you play.** Your code adds to it, removes from it, or loops over it as the dive goes on. A fixed list that you only read once does not count.
- **A file.** Your code reads a file or writes a file, and what is in the file affects the game or records something that happened during play.
- **Exceptions.** Your code uses `try` and `except` to handle an error that your feature could really run into, such as a missing file or a bad value in a file.

Loops, `if` statements, arithmetic, `input()`, and `print()` do not count as major ideas, because almost every program uses them.

Stay with what we have covered through Module 7. We have not covered classes, dictionaries, sets, or string methods yet, so they do not count as major ideas here. If you use something from outside the course, you will have to explain it very well in your video.

In your video, say which two ideas you used and show the lines where you used each one.

### 5. It does not break the game

The game still starts and runs, with your feature in it.

A small idea done well is a great project. A big idea that you cannot explain is not.

---

## You can change anything

**You are allowed to edit anything: `main.py` and `engine.py`.** Add code wherever it belongs. You do not need to mark or label your changes. I will compare your files to the originals to see what you did.

That includes changing **constants and numbers**. If you like the game better with different settings, change them. If your feature needs different settings to be fun, change those too.

Two things to remember:

- **Changing numbers is allowed, but it is not the feature by itself.** The project needs something new that you added: new code that makes the game play differently. Retuning is how you make that new thing work well.
- **Explain it in the video.** If you changed constants or edited `engine.py`, explain what you changed and why. That counts as part of your work.

If you edit `engine.py`, **submit it too**, along with `main.py`.

---

## You can reuse what you already have

You do not have to write everything from scratch. **You can use, copy, and imitate any code you have already been given**: the game's existing functions, your own checkpoints, examples from the book and the lectures, and the reference code in `main.py`. If something already exists that does most of what you need, use it. For example, a new object that floats in the water can be modeled on the creatures, and a new dashboard readout can copy the lines of an existing one. Reusing and adapting code is how real programmers work.

There is one condition: **whatever you reuse, you must understand it and be able to explain how it works in your video.**

---

## Ideas

**These are general ideas to get you thinking about what is possible.** You can cut an idea down, combine ideas, or invent your own, as long as your project still follows all of the rules above. In particular, every idea has to run during the dive and change how it plays, it has to reach the line minimum, and it has to use two major ideas. The sizes below are rough guides. Pick one that fits you, and remember that you will have to explain every line of it.

### Smaller (about 35 to 60 lines)

- **Oxygen bubbles.** Glowing bubbles drift up through the water. Fly into one to refill some oxygen. Keep the bubbles in a list of tuples, like the creatures. *Could use:* a list of tuples, functions with return values.
- **Ocean current.** At several depths, a current pushes the sub sideways. Store the currents in a list of tuples (top depth, bottom depth, strength), show a warning on the dashboard when you are in one, and make stronger currents push harder. *Could use:* a list of tuples, functions with return values.
- **Creature bumps.** When a creature touches the sub, it damages the hull, with a short cooldown between hits and a warning on the dashboard. *Could use:* functions with return values, a list.
- **Salvage.** Treasure sits at set depths in a list. Fly into it to collect it, and the more you collect, the more your oxygen refills. Save your best haul to a file and show it on the dashboard. *Could use:* a list of tuples, a file, exceptions.

### Medium (about 60 to 100 lines)

- **Upgrade shop.** Earn points for every creature you get close to, and spend them on upgrades: a stronger hull rating, a wider light, more oxygen. Keep the upgrades in a list of tuples (name, cost, effect). Open the shop with `E`, move with `W` and `S`, and buy with `SPACE`. *Could use:* a list of tuples, functions with return values.
- **Flares.** Press `E` to drop a flare that glows and slowly sinks. Creatures near a flare swim toward it and away from the sub. You have only a few flares. *Could use:* a list of tuples, functions with return values.
- **Missions.** Give the pilot a list of missions, such as "reach 800 m", "get within 20 meters of a creature", or "hold still for 10 seconds". Track progress, and when one is done, give a reward that changes the dive (more oxygen, a stronger light) and then give the next one. Remember which missions you finished in a file. *Could use:* a list of tuples, a file, exceptions.
- **Active sonar.** Press `E` to send a big scan that costs power. Creatures in a large radius light up on the screen for a few seconds, with a cooldown. *Could use:* functions with return values, a list.

### Bigger (100 lines or more)

- **Events.** Random events happen during a dive: a bloom of glowing plankton that refills oxygen, a storm of marine snow that cuts your sonar range, a school of fish that crosses the screen. Each event has a timer and changes something in the game for a while. *Could use:* a list of tuples, functions with return values, a file for a log.
- **Your own idea.** If you have something else in mind, build it, as long as it follows the rules.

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

**Keys:** `engine.key_down("E")` is `True` while the key is held. `engine.key_pressed("E")` is `True` only on the frame it is first pressed. Use `key_pressed` for things like "buy" or "drop a flare". The keys the game knows are `W A S D F L E SPACE TAB UP DOWN LEFT RIGHT`. `W`, `A`, `S`, `D` and `F` are already used. The others are free. If you want a key that is not on the list, you can add it to the `_KEYMAP` dictionary in `engine.py`, and then you will need to submit your `engine.py`.

**Time:** `engine.dt()` is the number of seconds since the last frame (a small number like `0.016`). `engine.now()` is the running time in seconds. Use these for timers and cooldowns. To show a message for a few seconds, save `engine.now() + 3.0` in a variable, and draw the message until `engine.now()` passes it.

**The submarine** (`sub`). You can read these and change them: `sub.depth`, `sub.x`, `sub.oxygen`, `sub.power`, `sub.hull`, `sub.light_on`, `sub.light_radius`, `sub.rated_depth` (how deep the hull is built for), `sub.ballast`, `sub.dive_rate`, `sub.rise_rate`, `sub.drift_speed`, and `sub.alive`.

**The creatures.** `creatures` is the list of `(x, depth, speed)` tuples from Checkpoint 7. `distance_to_creature(sub, creature)` gives a distance, and `sonar_contacts(sub, creatures)` gives the distances of the creatures your sonar can hear.

**Useful functions already in the file:** `format_distance(meters)` makes text like `"850 m"` or `"1.2 km"`. `distance_to_base(sub)` tells you how far away the recharge base is.

**Where to keep your feature's data.** If your feature needs to remember something between frames, make a variable or list near the top of the file, like `creatures`. Inside `frame()`, add it to the `global` line at the top so you can change it.

**Where to hook your code in.** `frame(sub, screen)` runs about 60 times a second. Updating, drawing, and reading keys all happen there. Most features add a few lines to `frame()` that call functions you wrote somewhere above it.

---

## The video

The video is worth **half of your grade**, and it is the main way I can see that you understand your work. **The video has to stand on its own, and it has to make it clear that the work is your own.** If it does not show that you understand your code and can explain it as if you wrote every line, **you will lose points, and you may receive a 0 for the project**, no matter how well the game works.

**You have to explain all of your code.** Go through every line that you wrote or changed, in order, and say what it does and why it is there. If your video ends and there is code you have not explained, the video was too short. Code that you do not explain earns no video credit.

The video should be **at least 7 minutes**, with your voice and a recording of your screen. **Every time given below is a minimum.** Most projects will need more. Plan on about 5 to 10 seconds for each line of code. Make the video as long as it takes to be abundantly clear that you know what you are talking about. A camera is optional.

Plan these parts:

1. **Introduction (at least 30 seconds).** Say your name, the name of your feature, and what it does in one sentence. Say which two major ideas from the list above you used.
2. **Demo (at least 1 minute).** Run the game and show the feature working during a dive. Before you do something, say what you expect to happen, then do it.
3. **Code walkthrough (at least 3 minutes, and usually much more).** Open your code and go through **every line you added or changed**. Do not skip the short or simple parts. For each function, loop, and decision, explain:
   - what it does, in plain words,
   - how it works, line by line,
   - **why** you wrote it that way (why a list and not separate variables, why a function and not code inside `frame()`),
   - where it connects to the rest of the game (which existing function calls your code, and where).

   Show the two major ideas by name when you reach them. Pick one moment in your feature and trace it with real numbers: "the sub is at depth 400, so this line gives..., then this happens...". If you changed constants or edited `engine.py`, say what you changed and why.
4. **Change something live (at least 1 minute).** Change one thing in your code **on camera**, such as a number, a condition, or what happens when something is true. Say what you think will happen, then run the game and show the result. The change has to alter how the feature behaves, not just a color or a word.
5. **A problem you hit (at least 1 minute).** Describe one thing that went wrong while you built it: an error message, a wrong result, a bug. Say how you figured out the cause and how you fixed it. If everything worked the first time, break something on purpose, show the error, and explain what it means.
6. **What you would add next (at least 30 seconds).** Say one thing you would add and which functions you would use.

**Tips for a good video:**

- Talk about your own code. Do not read a script word for word.
- Make the text on your screen big enough to read. Zoom the editor in. In Visual Studio Code on Windows, hold `Ctrl` and press `+` to make the text bigger, and hold `Ctrl` and press `-` to make it smaller.
- Keep the code you are talking about on the screen the whole time you talk about it.
- Slow down when you explain a hard part.
- It is fine to stumble or start a sentence again. A clear explanation matters more than a polished one.
- Record in one go, or in a few pieces, whichever is easier.

**How to record.** Use whatever you like, but it must be a real **screen recording** made on your computer. A phone filming your screen is not acceptable. Your voice and the text on the screen must be clear enough that I can follow every word. Record a short test first and play it back before you record the whole thing.

### Help and honesty

This project is meant to be something you can actually accomplish on your own, so choose an idea at your level.

**Do not use artificial intelligence (AI) tools to write or suggest code for this project.** That includes chatbots and code assistants. All the code you submit must be your own.

You are welcome, and even encouraged, to talk with your classmates: share ideas, explain things to each other, and help each other get unstuck. The project itself is still solo. Everyone builds and submits their own, the requirements are the same for everyone, and you write your own code. Do not copy a classmate's code.

You can also use your book, the lectures, the checkpoints, and internet searches to look things up and learn how something in Python works. The code you write is still yours: you can reuse and adapt code you were given (see "You can reuse what you already have"), but do not blindly paste in code you found online. If anything helped you with a specific part of your project, such as a classmate, a tutor, or a website that gave you an idea or showed you a technique, say so in the video: what it was, what it helped with, and what you learned from it. Then explain that part in your own words.

Whatever the source of an idea, you must be able to explain every line of your feature as if you wrote it, because you did. If you cannot, you cannot earn the video points for that part. Do not count on follow-up questions. The video has to do all of the explaining.

### You may be asked to explain it live

**I may ask any student to meet with me, in person or over Zoom, to explain their project.** I would ask you to open your code, walk through parts of it, answer questions about how and why it works, and sometimes make a small change on the spot. This can happen to anyone, whether or not anything seems wrong. If you cannot explain your own code in the meeting, or your explanation does not match your video, **you may receive a 0 for the project.**

---

## How to submit

Submit these in the Canvas assignment:

- **`main.py`**, your finished game.
- **`engine.py`, only if you changed it.** If you did not change it, leave it out.
- **Your video.** Upload the video file together with your code if it is small enough. If the file is too big, upload it to Canvas Studio, OneDrive, or YouTube (as unlisted), and paste the link in the comment box on the submission page. Make sure the link opens without asking for a login.

---

## How you are graded

| Part | Points |
|---|---|
| **Significant and noticeable.** You added something of your own that runs during the dive, clearly changes how the game plays, and is at least about 35 lines of real code. | 25 |
| **It works.** It does what you say it does, and the game runs without crashing. | 15 |
| **Course ideas.** Your new code uses at least two different major ideas from the list, and each one is a real part of the feature. | 10 |
| **Video: explaining the code.** You explain every line you wrote or changed: what it does, how it works, and why, and you connect it to the rest of the game, in a way that makes it clear you understand your work and could have written it. | 30 |
| **Video: live change and problem.** You change something on camera and predict the result, and you describe a real problem and how you solved it. | 15 |
| **Video: delivery.** It is a real screen recording of at least 7 minutes, the audio is clear, the screen is readable, and it includes the demo. | 5 |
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
- If your feature is too big, cut it down to the part that works. A smaller feature that works is better than a big one that does not, as long as it still follows the rules.
- Ask early. Send me the error message and the few lines around it.

---

## Extra credit

If I judge that your project goes above and beyond the requirements, and your video makes it clear that the work is well explained and a product of your own effort, I will grant extra credit. The exact amount is based on my judgment.
