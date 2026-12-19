# Fisch Autofish

A small Windows window that starts and stops an autofish macro for the Roblox game Fisch. It runs the macro on the MacroSight engine; it does not change the macro file.

- **Start:** F6 or the Start button. The button waits for the macro's start delay (3 s); F6 starts at once.
- **Stop:** F8 or the Stop button.
- **This run:** the window shows the status, the run time and the fish caught.

## What is in this repo

- `fisch.py`: the start/stop window (PySide6).
- `fisch.ico`: the window and taskbar icon.
- `macro/macro.json` and `macro/assets/`: the Fisch Autofish macro (id `m_dfd236`) and the screen images it looks for.
  - Main loop: equip the rod, shake, switch to the cast or the reel.
  - Cast: a perfect cast, released when the white bar reaches the green mark.
  - Reel: the tracking minigame holds Space.
  - Catch counter: counts the fish caught in a run.

The MacroSight engine (`macrosight/`) is **not** in this repo. `fisch.py` needs it to run.

## Set up

1. Put `fisch.py` and `fisch.ico` in the MacroSight app folder, next to `main.py` and the `macrosight/` folder.
2. Copy the `macro` folder to `%APPDATA%\MacroSight\macros\m_dfd236`, so that `macro.json` and `assets\` are directly inside it.
3. Install the requirements of MacroSight with Python 3.13 (PySide6, opencv-python, mss, numpy, pynput).
4. Start it with `pyw -3.13 fisch.py`.

The macro was made on a 1920 × 1080 screen with Roblox in front. Only one window can be open at a time.

## Discord

The Discord status message is turned off in this copy and the webhook is empty. To use it, open the macro in MacroSight, paste your own webhook in the Discord safeguard and turn it on. Never commit a real webhook URL: anyone who has it can post in your channel.
