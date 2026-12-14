# LUMEN: one-time setup

You need **Python 3.10 or newer** and the **pygame-ce** library. We install the
library into a *virtual environment* ("venv"), a private box of libraries that
lives in this project folder and can't break anything else on the computer.

You do this **once**. There are two ways: with VS Code (easiest), or in a
terminal.

---

## The easy way: VS Code (recommended)

With this route you set the environment up once and **never activate anything
again**. VS Code uses the venv automatically for the Run button and for every
terminal it opens.

1. Install the **Python** extension from Microsoft (Extensions sidebar, search
   "Python", Install) if you don't already have it.
2. **File > Open Folder** and open the `lumen` project folder.
3. Press `Ctrl+Shift+P`, type **Python: Create Environment**, press Enter, then either just do the suggested quick option which should be using your latest Python version and any dependencies or go step by step by doing the below:
   - choose **Venv**
   - choose a Python 3.10+ interpreter when asked
   - when it asks if you have dependencies, select that option and
     confirm. (This step only appears if `requirements.txt` is in the folder you
     opened. If you don't see it, that's fine, because step 5 covers it.)
4. Wait for the notification in the bottom-right to finish. VS Code has now made
   a `.venv` folder.
5. **Confirm the library is installed.** Open a terminal
   (**Terminal > New Terminal**, where the prompt shows `(.venv)`) and run:
   ```
   python -m pip install -r requirements.txt
   ```
   If step 3 already installed it, this just prints "Requirement already
   satisfied", which is harmless. If step 3 never offered the checkbox, this is what
   actually installs pygame-ce.

From now on:

- The **Run button** (the ▶ triangle, top-right of an open file) runs your code
  with the venv.
- Any terminal you open with **Terminal > New Terminal** is already switched to
  the venv, and you'll see `(.venv)` at the start of the prompt. You do **not** type
  an activate command.

To run a checkpoint: open its `main.py` and click ▶, or in the VS Code terminal:

```
cd checkpoints\cp02_io
python main.py
python check.py
```

> Already made a `.venv` some other way? Skip step 3. Instead press
> `Ctrl+Shift+P` > **Python: Select Interpreter** > pick the one whose path
> contains `.venv`.

---

## Reading the briefing files (`.md`)

Every checkpoint has a `briefing.md`. Markdown (`.md`) files are just text with
light formatting. They are readable in any editor, but nicer when rendered:

- **VS Code** (already installed): open the `.md` file and press `Ctrl+Shift+V`
  (`Cmd+Shift+V` on Mac) for a formatted preview. Or click the little
  *Open Preview to the Side* book icon at the top-right of the editor.
- **No VS Code:** paste the text into a free web viewer such as [stackedit.io](https://stackedit.io)
  or [dillinger.io](https://dillinger.io), or install a free reader like
  [MarkText](https://www.marktext.cc).

---

## The manual way: a terminal

Use this if you're not using VS Code. The catch: you must **activate the venv
again every time you open a new terminal** (see "Every session" below).

### Windows: PowerShell

```powershell
cd "$HOME\Documents\lumen"        # wherever you unzipped the project

python -m venv .venv              # make the venv (creates a .venv folder)
.\.venv\Scripts\Activate.ps1      # turn it on; the prompt now shows (.venv)
python -m pip install -r requirements.txt
```

If step 2 gives a red *"running scripts is disabled on this system"* error,
Windows is blocking the activate script. Run this once, answer `Y`, and try
again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Still blocked (locked-down lab machine)? Don't activate at all. Call the venv's
Python directly every time instead:

```powershell
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe check.py
```

### Windows: Command Prompt (cmd)

```bat
cd "%USERPROFILE%\Documents\lumen"
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

### macOS / Linux

```bash
cd ~/Documents/lumen
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Every session (manual way only)

Each time you open a new terminal to work, turn the venv on first:

| Shell | Command |
|---|---|
| PowerShell | `.\.venv\Scripts\Activate.ps1` |
| cmd | `.venv\Scripts\activate.bat` |
| macOS / Linux | `source .venv/bin/activate` |

You should see `(.venv)` in the prompt. Then `cd` into the checkpoint folder and
run `python main.py` / `python check.py`. When you're done, `deactivate` or just
close the terminal.

---

## Check it worked

With the venv active (or via the VS Code Run button), run:

```
python -c "import pygame; print('pygame', pygame.version.ver, 'OK')"
```

You should see something like `pygame 2.5.8 OK`. A short pygame line above it is
normal.

If you see `ModuleNotFoundError: No module named 'pygame'`, the libraries didn't
install into the environment you're using. See the table below.

---

## Common problems

| What you see | What it means | Fix |
|---|---|---|
| `python` is not recognized | Python isn't on PATH | Reinstall Python from python.org, tick **"Add python.exe to PATH"** |
| `(.venv)` never appears in the terminal | activation didn't run | Re-run the activate line for your shell; on PowerShell see the ExecutionPolicy note above. Or use VS Code, which does it for you. |
| `ModuleNotFoundError: pygame` | you're running a Python that isn't the venv | VS Code: `Ctrl+Shift+P` > *Python: Select Interpreter* > pick `.venv`. Terminal: activate the venv, then re-run `python -m pip install -r requirements.txt` |
| `ModuleNotFoundError: No module named 'pygame'` right after you made the venv | the venv exists, but the library was never installed into it | Open a terminal in VS Code (`Terminal > New Terminal`) and check that the prompt starts with `(.venv)`. Then run `python -m pip install -r requirements.txt`. If there is no `(.venv)`, pick the interpreter first (`Ctrl+Shift+P` > *Python: Select Interpreter* > the one with `.venv` in its path), then open a new terminal. |
| you ran `pip install pygame` yourself | this project uses `pygame-ce`, and the two conflict | Run `python -m pip uninstall pygame pygame-ce`, then `python -m pip install -r requirements.txt`. You still write `import pygame` in your code. |
| pip tries to "build wheel" then fails | your Python is too new/old for this pygame-ce | Use Python 3.10-3.13, or ask the instructor for an updated `requirements.txt` |
| window opens then closes instantly | that was `check.py` or headless mode | run `python main.py` instead; press ESC to close the game window |
| `.venv` folder got huge / synced to OneDrive | it's ~60 MB of libraries | it's fine to delete `.venv` and rebuild it any time |
