# Fisch Autofish

A Windows macro that fishes for you in the Roblox game Fisch: it casts, presses SHAKE, plays the reel and casts again. It is made to run for hours.

It only looks at the screen and sends normal mouse and keyboard input. It does not read or change Roblox itself.

> **Tested in the real game only for a short while:** version 3.0 caught 6 of 7 fish with Rod Of The Depths, version 3.3 (the same macro as 3.7) caught 23 of 23, and Pinion's Aria works too. The changes in 3.8 and 3.9 have only been tried in a simulated game, and on pictures and recordings of the real one. If it does not work for you, [version 1.3](../../releases/tag/v1.3) is still there.
>
> Macros can be against the rules of Roblox or of Fisch. You use it at your own risk.

## Download

Get **[Fisch-Autofish.exe](../../releases/latest/download/Fisch-Autofish.exe)**. There is nothing to install.

Windows may warn that the app is from an unknown publisher, because the exe is not signed. Click **More info**, then **Run anyway**.

**Updates:** from version 3.0 on, the app tells you when there is a new version and can update itself. If you have version 2.0 or older, download this one by hand once. Versions 3.8 and 3.9 build on 3.7, which is version 3.3 again.

## Use

1. Open Fisch, hold your rod and stand by the water.
2. Start Fisch Autofish and pick your rod. You can search for it by name, and every rod has a picture. If it is not in the list, pick **Other rod**.
3. Click on the Roblox window and press **F6**.

The window then makes itself small. A box on the screen shows the state, the run time and how many fish were caught.

| Key | What it does |
|---|---|
| **F6** | Start or pause |
| **F7** | Change the drawings over the reel. While it shakes, nothing is drawn |
| **F8** | Stop and close |

You can change these keys in **Settings**. On many laptops you must hold **Fn** for them.

The macro casts with the mouse and holds the bar in the reel with **Space**. If the game does not react to Space, it goes on with the mouse. You can also pick the mouse yourself: **Settings**, **Hold the bar with**.

The macro lets go of everything when you pause, close it, or click on another window.

**A safe first try:** open **Settings**, turn on **Only watch, press nothing**, press F6 and fish by hand. The red box should follow the bar and the pink line the fish.

## The right rod

The macro reads the names in the hotbar. If you hold another rod than the one you picked in the app, it puts that rod away and shows a red message in the middle of the screen. It casts nothing until the right rod is there. If the right rod is already in the hotbar, it takes it out itself. An enchant in front of the name, like **Insight** Rod Of The Depths, does not matter.

With **Other rod** picked, every rod is fine. If a name cannot be read, for example in a very small window, the macro uses the place from **Settings** and does not stop you.

## Away for hours

- **It looks at the screen to find out what is going on.** It reads the hotbar, finds the rod you have chosen by its name, takes it out and sees whether it is in the hand. If nothing happens after a cast, it takes the rod out again and goes on. If the names cannot be read, **Place in the hotbar** in Settings counts.
- **It reads the word SHAKE** before it clicks, so that it does not click on the hotbar or other texts. This uses the text recognition that Windows has built in, without the internet.
- **Perfect casts:** it watches the power bar and lets go at the top. It finds the bar from most camera positions. If the camera hides it, it uses a fixed time.
- **Discord:** paste the address of your own webhook in Settings. You get one message that updates itself, and that deletes itself 10 minutes after the macro has ended. If you close the app before that, the message stays until you open the app again.
- If Roblox loses the connection, the macro stops and tells you so. It does not join the game again.

## What the settings do

Every setting has a small **!** beside it. Click it to read what the setting does and when to change it.

## Tips

- Turn off **Higher Brightness** and **Higher Saturation** in the settings of Fisch.
- Use low graphics. A steady 60 FPS or more matters more than a nice picture.
- White sky, snow and lightning behind the reel are the hardest to read. Something dark and plain is the easiest.
- Do not cover the reel with other windows, and do not move the mouse while it fishes.

It is made for any window size, full screen or in a window, on any monitor.

## Rods

The macro measures how the bar moves and remembers it for each rod, so the first reel with a new rod can be worse than later ones. The list has 293 rods. Only Rod Of The Depths, the Flimsy Rod and Pinion's Aria have been tested in the real game so far.

These rods have rules of their own, and the macro plays them. Most of that was built from published descriptions, and Black Fairy and Oppressor from recordings of real reels. Pinion's Aria is confirmed in the real game, the others may fail there:

| Rod | What the macro does |
|---|---|
| Pinion's Aria | Puts the bar under every falling note |
| Dreambreaker | Turns its controls around from 40 % progress on |
| Requiem | Presses and lets go on a steady beat while the fish is on the bar |
| Record Breaker | Presses the special action key when the marker is on the coloured part |
| Verdant Oath | Keeps the fish on the green part of the bar. Often fails with the hardest fish |
| Remembrance | Keeps the light fish on the bar and the dark one off it (only the Living mode) |
| Black Fairy | Presses the special action key when the line of the Soul Judgement is in the middle. Knows the normal look and the skin Northern Truth |
| Oppressor | Moves the bar to the white corners and parries while they glow. Knows the normal look |

**Special action key:** Black Fairy, Oppressor and Record Breaker need it. Pick the same key in **Settings** as in the settings of Fisch. It is Shift in both, unless you changed it.

**Not supported yet:** Bellona's Waraxe, Lullaby, Silly Fun Happy Rod and Tranquility Rod.

## If something goes wrong

| Problem | Try this |
|---|---|
| "Roblox window not found" | Open Roblox. It must be the normal Roblox player. |
| "Click on the Roblox window" | Click on the game once. |
| "You're holding the wrong rod" | Pick the rod you use in the app, or take out the rod you picked. |
| It does not cast | Hold the rod in your hand, stand by water, press F6. |
| It does not press SHAKE | Settings, **How to press SHAKE**: try the other choices. |
| The bar does not move in the reel | Settings, **Hold the bar with**: pick **Mouse**. |
| Oppressor or Record Breaker: the bar is on the mark but nothing happens | Settings, **Special action key**: pick the key that you use in Fisch. |
| The picture stays black | Settings, More settings: turn on **Slow screen capture**. |

Settings and the log are in `%LOCALAPPDATA%\FischAutofish`. The app only uses the internet to look for a new version here on GitHub (you can turn that off) and for your own Discord webhook, if you give it one.

## Credits

Rod pictures: [Fischipedia](https://fischipedia.org), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Font: Rubik, SIL Open Font License 1.1.
