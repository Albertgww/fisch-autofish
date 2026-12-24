# Fisch Autofish

A Windows macro that fishes for you in the Roblox game Fisch: it casts, presses SHAKE, plays the reel and casts again.

It only looks at the screen and sends normal mouse and keyboard input. It does not read or change Roblox itself.

> **Version 2.0 is completely new, and it has only been tested against a simulated game so far, not in the real Fisch.** If it does not work for you, [version 1.3](../../releases/tag/v1.3) is still there.
>
> Macros can be against the rules of Roblox or of Fisch. You use it at your own risk.

## Download

Get **[Fisch-Autofish.exe](../../releases/latest/download/Fisch-Autofish.exe)**. There is nothing to install.

Windows may warn that the app is from an unknown publisher, because the exe is not signed. Click **More info**, then **Run anyway**.

## Use

1. Open Fisch, hold your rod and stand by the water.
2. Start Fisch Autofish and pick your rod. If it is not in the list, pick **Other rod**.
3. Click on the Roblox window and press **F6**.

| Key | What it does |
|---|---|
| **F6** | Start or pause |
| **F7** | Show or hide the overlay |
| **F8** | Stop and close |

On many laptops you must hold **Fn** for these keys. You can also click **Start** in the window and then click on Roblox.

The macro lets go of the mouse when you pause, close it, or click on another window.

**A safe first try:** open **Settings**, tick **Only watch, press nothing**, press F6 and fish by hand. The red box should follow the bar and the pink line the fish.

## Tips

- Point the camera at something dark and plain, and keep it still. White sky, snow and lightning are the hardest.
- Turn off **Higher Brightness** and **Higher Saturation** in the settings of Fisch.
- Use low graphics. A steady 60 FPS or more matters more than a nice picture.
- Do not cover the reel with other windows, and do not move the mouse while it fishes.

## Screen size

It is made for any window size, full screen or in a window, on any monitor.

## The overlay

It draws over the game what the macro looks at. Clicks go through it.

- **Yellow or green box:** where it watches for the reel. Green means the reel was found.
- **Blue frame:** where it looks for SHAKE. The pink ring is the button it found.
- **Dashed box:** where it looks for the power bar while casting.
- **During a reel:** a live copy of the reel with the bar in red and the fish in pink, and below it the plan for the next half second.
- **The list on the right:** what every technique measures at that moment.

## Rods

The macro measures how the bar moves and remembers it for each rod, so the first reel with a new rod can be worse than later ones. The list has 291 rods. None of them has been tested in the real game yet.

These seven have their own rules and are **not supported yet**: Bellona's Waraxe, Dreambreaker, Lullaby, Remembrance, Silly Fun Happy Rod, Tranquility Rod and Verdant Oath.

## If something goes wrong

| Problem | Try this |
|---|---|
| "Roblox window not found" | Open Roblox. It must be the normal Roblox player. |
| "Click on the Roblox window" | Click on the game once. |
| "No cast seen three times" | Hold the rod in your hand, stand by water, press F6. |
| It does not press SHAKE | Settings, Shake: try **Mouse click** or **Keyboard (UI navigation)**. |
| The picture stays black | Settings: tick **Slow screen capture**. |

Settings and the log are in `%LOCALAPPDATA%\FischAutofish`. Nothing is sent over the internet.
