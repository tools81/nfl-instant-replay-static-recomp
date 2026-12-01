NFL Instant Replay (Philips CD-i) for Windows
=============================================

This is a PC port of the Philips CD-i game NFL Instant Replay. You are the
referee: watch a real NFL play, then make the call before the clock runs
out. It runs the game from YOUR OWN copy of the disc: no game files are
included. You need the disc as a disc image in .cue/.bin form (raw
2352-byte sectors), for example "NFL Instant Replay (USA).cue" and ".bin".

Getting started
---------------
Installer: run NFLInstantReplay-<version>-setup.exe. It asks for the folder
  with your .cue/.bin files, then adds Start menu (and, if you like,
  desktop) shortcuts.
Portable zip: unzip NFLInstantReplay-<version>-portable.zip anywhere and run
  instantreplay.exe. The first time, it asks you to select the .cue or .bin.

Making a call
-------------
The four answers sit next to up, right, left and down arrows. HOLD the
direction of your answer and press button 1 while still holding it. The
game drops the selection as soon as the stick is back in the middle, so
letting go first and then pressing does nothing.

In the locker-room menu, move the green cursor and press button 1.

Everything stays in this folder
-------------------------------
The program writes only next to itself; nothing goes to AppData or the
registry (except the installer's own uninstall entry). The graphics shaders
are built into instantreplay.exe, and no runtime libraries need installing.
  saves\   the game's own save (CD-i NVRAM), quicksave_1..10.sav,
           settings.ini, disc_path.txt (where your disc image is),
           recomp.log
To move the game, move the whole folder. (The --portable option in the
shortcuts is the default behaviour and may be left out.)

Controls
--------
Move the cursor / choose   arrow keys (Shift = faster), gamepad stick or D-pad
Button 1 (select)          Z, Space, A, Enter     gamepad A
Button 2                   X, Ctrl, S             gamepad B, Y
F2                         quicksave to the selected slot
F3                         select the next slot (1-10)
F4                         load the selected slot
F8                         video upscaling on/off
F9 / F10 / F11             aspect ratio / filter / fullscreen (or Alt+Enter)
Tab (hold)                 fast forward
Esc                        quit

Quicksaves only load in the version that made them: after an update, older
quicksaves are refused (the game's own save is kept).

Responsiveness
--------------
Run-ahead: the picture is emulated 2 fields ahead of the game, which removes
the game's own delay in showing cursor movement. If your PC can't keep up,
it steps down to 1 field, then off, and says so on screen.
The cursor is drawn at 60 frames per second, gliding between the positions
the game gives it.

Updates
-------
When the game starts it checks GitHub for a newer release. If there is one,
it asks whether to install it; saves and settings are kept. Answer No to
skip that version. To turn the check off, start the game with
--no-update-check.

Other options
-------------
instantreplay.exe "path\to\game.cue"   use a disc image without changing the saved one
--runahead N                            run-ahead fields (0-4, default 2)
--upscale 0|1                           video upscaling
--no-smoothing                          no 60 Hz cursor smoothing
--fullscreen, --windowed, --gdi         window options
--version                               print the version

Source and bug reports: https://github.com/tools81/nfl-instant-replay-static-recomp
