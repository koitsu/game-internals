# Hikaru Genji - Roller Panic (J) (disk)

Hikaru Genji - Roller Panic (Japan).fds

- MD5: 30efca05341e65ff0a6af7514a4da591
- SHA1: 261c2291a685d38222786b1c8104d13a11a4c0da
- SHA256: 4c0005ff4c6c01f2af2d741b778dd28f98aa964f1d152a35a282e761076e5c52

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
