# Obocchama-kun (J)

Obocchama-kun (Japan).nes

- MD5: 4ad8e48bc69f082cd88e3c4596df3114
- SHA1: 4c2175dc5a2160b2211566a643a9de4ade08ef3d
- SHA256: 31174d9cfe538bf8c22eb295b26807292587b851cc466f61a2566462b2454b5f

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C0EF, RESET $FFD9, IRQ $C35B.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

The controllers are read at bank 7 `$E535`. `$E510` joins both controllers in `$8E` and `$8F`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Two places look like codes but do nothing:

- Bank 0 `$81D2`: B held on the title when Start or A is pressed sets `$0496` to `$80`. Only the title itself reads `$0496`, for its moving picture, and it is cleared when the title comes back.
- Bank 0 `$8065`: the button that leaves another screen (Start, A or B, kept in `$0497`) picks the values that a player starts with from the tables at `$80FD`-`$810C`. The values for the three buttons are the same.

Each player's own buttons are taken from `$88,y` and `$8A,y` (bank 7 $CBDA to $CC44) and copied to `$0469` (held) and `$046A` (new). `$7A42` says which controller a player has; with bit 7 the computer plays. All tests look for one button at a time: A, B or a direction in the menus and on the map, Start (bank 6 $98A7) or A to go on. Reset clears the memory and looks at no buttons.
