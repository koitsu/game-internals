# Great Deal (J)

Great Deal (Japan) (En).nes

- MD5: e65e59bdf4aad6071742023037ce4f3d
- SHA1: 85a21558103d919fb1e820927a462b255d88694d
- SHA256: 0a7ef9196b0aa4b599092a4a15f5f16a3209d24154f82fb0b3f902836a6e6982

## Secrets

### Begin at a higher level

1. Plug in a second controller. On the menu choose 1 PLAYER and press **Start**.
2. A black page with LEVEL 1 comes. Press **A + B on controller 2**, both in the very same moment. The number goes up by one.
3. You can do it several times, but you have only about two seconds for all of them. Then the game begins at that level.

Confirmed: tried in the emulator: three presses, and the game began at LEVEL 4. A + B on controller 1 does nothing. There seem to be ten levels; we did not go higher than 4.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $F4B6, RESET $FFB4, IRQ $F4DF.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 7 $F8C5. Buttons in `$31`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The word that the script found is only a mark in the RAM: with it the game sees after Reset that it was already running. The word is "Wani".

### The level

- Bank 7 $CE68 is the loop of the page with the number of the level. `$05E0` counts down; in the first 128 frames $CE72 looks at the new presses of controller 2, `$32`. If they are exactly $C0 in one frame, `$04CA` (the level, from 0) goes up by 1 and $CFCE writes the new number. Nothing limits it. The tables of the levels (bank 7 $D252 and after it) have ten places.
- Start or Select on controller 1 ends the page early.

Seen in MesenCE (31 December 2026): three presses: `$04CA` = 1, 2, 3, then LEVEL 4 in the game. Control run with A + B on controller 1: `$04CA` = 0, then LEVEL 1.
