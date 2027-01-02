# Fisch Autofish

A Windows macro that fishes for you in the Roblox game Fisch: it casts, presses SHAKE, plays the reel and casts again. It is made to run for hours.

It only looks at the screen and sends normal mouse and keyboard input. It does not read or change Roblox itself.

> **Tested in the real game only for a short while:** version 3.0 caught 6 of 7 fish with Rod Of The Depths, version 3.3 (the same macro as 3.7) caught 23 of 23, and Pinion's Aria, Black Fairy, Oppressor, Noiseform and Bellona's Waraxe work too. Noiseform caught 9 of 9 fish with version 3.14, in the new look that the game gave it on 2026-12-31. Version 3.15 caught 102 of 102 fish in one session and equipped the chosen rod 4 of 4 times. The slider for the cast, new in 3.16, did not work well in the real game: the macro often took letters of the chat for the power bar. Version 3.17 fixes that. It finds the right bar in all recordings of the real game, but has not been tried live there yet. The other new rods of 3.10 have not been tried there either. The rules of the other special rods have only been tried in a simulated game and on recordings of the real one. If it does not work for you, [version 1.3](../../releases/tag/v1.3) is still there.
>
> Macros can be against the rules of Roblox or of Fisch. You use it at your own risk.

## Download

Get **[Fisch-Autofish.exe](../../releases/latest/download/Fisch-Autofish.exe)**. There is nothing to install.

Windows may warn that the app is from an unknown publisher, because the exe is not signed. Click **More info**, then **Run anyway**.

**Updates:** from version 3.0 on, the app tells you when there is a new version and can update itself. The bottom of the first page always shows your version and whether a newer one is ready. Click on it to look right away. While the macro runs, the box on the screen says it too.

**Your app never offers an update?** Then download this version by hand once and replace the old file. On some PCs, versions 3.0 to 3.16 cannot make a safe connection to GitHub and say nothing about it, and version 2.0 and older never look. After that, the app tells you about every new version.

## Use

1. Open Fisch, hold your rod and stand by the water.
2. Start Fisch Autofish and pick your rod. You can search for it by name, and every rod has a picture. If it is not in the list, pick **Other rod**.
3. Click on the Roblox window and press **F6**.

The window then makes itself small. A box on the screen shows the state, the run time and how many fish were caught.

| Key | What it does |
|---|---|
| **F6** | Start or pause |
| **F7** | Change the drawings over the reel. While it shakes, only the full drawings show something: a frame around the place where SHAKE can appear |
| **F8** | Stop and close |

You can change these keys in **Settings**. On many laptops you must hold **Fn** for them.

The macro casts with the mouse and holds the bar in the reel with **Space**. If the game does not react to Space, it goes on with the mouse. You can also pick the mouse yourself: **Settings**, **More settings**, **Hold the bar with**.

The macro lets go of everything when you pause, close it, or click on another window.

**A safe first try:** open **Settings**, **More settings**, turn on **Only watch, press nothing**, press F6 and fish by hand. The red box should follow the bar and the pink line the fish.

## The right rod

The macro reads the names in the hotbar and uses the rod that you picked in the app. If that rod is in the hotbar, it takes it out. If it is not, the macro opens the **Equipment Bag**, searches for the rod, equips it and closes the bag again. That takes about 6 seconds and moves your mouse. It works with both layouts of the bag: for the small tiles it changes to the large cards for a moment and then back again. The bag can be in your hotbar or not. You can turn this off in **Settings**: **Equip the chosen rod by itself**.

If that does not work, for example because you do not own the rod, the macro puts the wrong rod away and shows a red message in the middle of the screen with the reason. It casts nothing until the right rod is there. An enchant in front of the name, like **Insight** Rod Of The Depths, does not matter.

With **Other rod** picked, every rod is fine. If a name cannot be read, for example in a very small window, the macro uses the place from **Settings** and does not stop you.

## Away for hours

- **It looks at the screen to find out what is going on.** It reads the hotbar, finds the rod you have chosen by its name, takes it out and sees whether it is in the hand. If nothing happens after a cast, it takes the rod out again and goes on. If the names cannot be read, **Place in the hotbar** counts (Settings, More settings).
- **It shakes as fast as the game allows.** SHAKE only appears in the middle part of the window, so the macro only looks there, and it knows the button by its picture. That takes a few thousandths of a second. The mouse is already on the next button when the game takes the next press, and the macro learns how short that pause can be. Only when no button is found there, it searches the whole window and reads the letters, so that it does not click on other texts.
- **Casts as far as you like:** with **How far to cast** in Settings you choose the power of the cast, from 10 % to a perfect cast. The macro watches the power bar and lets go at that height. It finds the bar from most camera positions. If the camera hides it, the macro can only guess the time, so the distance varies. If no fish bites, the line may be on the ground: move the slider.
- **Discord:** paste the address of your own webhook in Settings. You get one message that updates itself, and that deletes itself 10 minutes after the macro has ended. If you close the app before that, the message stays until you open the app again.
- If Roblox loses the connection, the macro stops and tells you so. If you want, it joins the game again and walks back, see below.

## Joining again after a disconnect

This is new in 3.20, **off by default, and not tried after a real disconnect yet**. It is in **Settings**, **After a disconnect**.

1. Stand at your spawn point and press **Record the way back**. Walk to your fishing spot and press **F6** there.
2. Go back to the spawn point and press **Replay it as a test**. You should end up at your spot.
3. Turn on **Join again and walk back**.
4. Put in your Discord webhook and your Discord user ID. Then you get a message that calls you, with a picture of the game.

After a lost connection the macro presses **Reconnect**, waits until the hotbar is back, walks your way, takes the rod and fishes on. Your numbers go on.

- **It does not check where you stand.** If the walk goes wrong, it casts at the wrong place until you look at the picture.
- **It never joins again after a kick or a ban.** It only answers the error codes of a lost connection. Any other code, or a message that it cannot read, ends the macro and calls you.
- If the game does not load within 3 minutes, or the connection is lost more than 5 times in an hour, it stops and calls you.
- F6 and F8 stop it at any time.
- The walk is saved only on your PC: your walking keys, the camera and the times, nothing else that you type. Record it again when your spawn point, your speed or the camera speed changes.

**To try it without a disconnect**, stand at your spawn point and press **Start the practice**. A pretend message lies over the game, and the macro does the rest for real. **Kicked** shows that it stops, **Stuck** is a game that never loads.

## What the settings do

Every setting has a small **!** beside it. Click it to read what the setting does and when to change it.

## Tips

- Turn off **Higher Brightness** and **Higher Saturation** in the settings of Fisch.
- Use low graphics. A steady 60 FPS or more matters more than a nice picture.
- White sky, snow and lightning behind the reel are the hardest to read. Something dark and plain is the easiest.
- Do not cover the reel with other windows, and do not move the mouse while it fishes.

It is made for any window size, full screen or in a window, on any monitor.

## Rods

The macro measures how the bar moves and remembers it for each rod, so the first reel with a new rod can be worse than later ones. The list has 293 rods. Only Rod Of The Depths, the Flimsy Rod, Pinion's Aria, Black Fairy, Oppressor, Noiseform and Bellona's Waraxe have been tested in the real game so far.

These rods have rules of their own, and the macro plays them. Pinion's Aria, Black Fairy, Oppressor, Noiseform and Bellona's Waraxe are confirmed in the real game. The others were tried on recordings of real reels and in a simulated game, and may still fail in the real one:

| Rod | What the macro does |
|---|---|
| Pinion's Aria | Puts the bar under every falling note |
| Black Fairy | Presses the special action key when the line of the Soul Judgement is in the middle. Knows the normal look and the skins Northern Truth and Bitter Bass |
| Oppressor | Moves the bar to the white corners and parries while they glow, and parries the ball again when it comes back. Knows the normal look and the skin Hook of the Lamb |
| Dreambreaker | Turns its controls around from 40 % progress on, and back again below it |
| Requiem | Presses and lets go on a steady beat while the fish is on the bar |
| Record Breaker | Presses the special action key when the marker is on the coloured part |
| Verdant Oath | Keeps the fish on the green part of the bar. Often fails with the hardest fish |
| Remembrance | Keeps the light fish on the bar and the dark one off it (only the Living mode) |
| Lullaby | Clicks only while the metronome's hand is on a lit part |
| Apollo's Sunshot | Reads its see-through bar by the charge meter above it, and lets go at the right moment when the meter is full |
| Bellona's Waraxe | Plays both reels at once, one with each mouse button |
| Tranquility Rod | Reads the four keys and presses each note when it arrives |
| Noiseform | Moves the bar to the zone that fits the warning signs |
| Ancient Idol Rod | Keeps the fish off the bar during Idol's Curse, and on it during Golden Blessing |
| Stellarwave Melody | Holds the bar and clicks the twelve signs in the right order |
| Halibut Harpoon | Covers the fish and the place of the harpoons with the bar at the same time |
| MiguRod | Moves the bar off the "!" marks and presses Shift when the line is in the middle of the meter. Knows the normal look |
| Splitbranch Twig | Clicks the rarer one of the two fish |
| Silly Fun Happy Rod | Follows the reel when it spins, jumps about or fades |

**Special action key:** Black Fairy, Oppressor and Record Breaker need it. When you have picked one of them, this setting appears in **Settings**. Pick the same key as in the settings of Fisch. It is Shift in both, unless you changed it.

## If something goes wrong

| Problem | Try this |
|---|---|
| "Roblox window not found" | Open Roblox. It must be the normal Roblox player. |
| "Click on the Roblox window" | Click on the game once. |
| "You're holding the wrong rod" | Pick the rod you use in the app, or take out the rod you picked. |
| It does not cast | Hold the rod in your hand, stand by water, press F6. |
| It does not press SHAKE | Settings, **How to press SHAKE**: pick **Mouse**. |
| The bar does not move in the reel | Settings, More settings, **Hold the bar with**: pick **Mouse**. |
| Oppressor or Record Breaker: the bar is on the mark but nothing happens | Settings, **Special action key**: pick the key that you use in Fisch. |
| The app never offers an update | If the first page does not show your version at the bottom, your app is older than 3.19: download it by hand once. If it says that it could not look for updates, click on that line to see why. |
| The picture stays black | Settings, More settings: turn on **Slow screen capture**. |

Settings and the log are in `%LOCALAPPDATA%\FischAutofish`. The app only uses the internet to look for a new version here on GitHub (you can turn that off) and for your own Discord webhook, if you give it one. The picture of the game goes only to that webhook.

## Credits

Rod pictures: [Fischipedia](https://fischipedia.org), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Font: Rubik, SIL Open Font License 1.1.
