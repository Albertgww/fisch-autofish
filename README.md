# Fisch Autofish

A small Windows window that starts and stops an autofish macro for the Roblox game Fisch.

## Download

Get **Fisch-Autofish.exe** from the [latest release](../../releases/latest). There is nothing to install, and it works on any Windows PC: the macro is inside the exe.

Windows may warn that the app is from an unknown publisher, because the exe is not signed. Click **More info**, then **Run anyway**.

## Use

1. Open Roblox and join Fisch. Any screen size works, for example 1920 × 1080 or 2560 × 1440. Roblox can be full screen (F11) or in a window, on any monitor.
2. Start Fisch Autofish.
3. Press the start key (**F6** at first) in the game, or click **Start**. The Start button waits 3 s so you can click back into Roblox.
4. Press the stop key (**F8** at first) or click **Stop** to stop.

The window shows the status, the run time and the fish caught in this run. Only one window can be open at a time.

## Screen size

The macro was made on a 1920 × 1080 screen. On each start the app finds the Roblox window and fits the macro to its size and place. The status then shows what it found, for example **Running (Roblox 2560×1440, ×1.33)**.

If the status says **No "Roblox" window found**, Roblox was minimised or closed when the run started. Open the game, then start again.

On a screen of another size the first few fish can take a moment longer, while the app works out how big Fisch draws its buttons there.

## Change the keys

On many laptops F6 and F8 change the volume or brightness unless you hold **Fn**, so nothing happens. Pick other keys:

1. Click **Start key** or **Stop key** in the window.
2. Press the key you want, for example Page Up or P. Esc cancels.

The keys are saved and used next time too. Keys the macro presses itself (Space, E, the arrow Right) can't be picked, and Start and Stop can't share a key.

## Where the macro is kept

On first start the exe copies its macro to `%APPDATA%\MacroSight\macros\m_dfd236`. A copy that an older version of the exe put there, and that was never changed, is replaced with the new one. Any other macro there is used as it is and never overwritten. The copy in the exe has no Discord messages.
