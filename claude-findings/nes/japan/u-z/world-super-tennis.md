# World Super Tennis (J)

World Super Tennis (Japan).nes

- MD5: 44022b2e6740375d184f10d46ee9a08f
- SHA1: a800ee6a631405f1391f7fca02a4d60048be87bd
- SHA256: cd97634517ea55af5b9148e5ba5aa5ebd5d517333484ec9d281d3aa625882269

## Secrets

### A secret that was switched off

The code for one more secret is complete in the cartridge, but the makers switched it off before the game was sold. **You cannot see it with the normal game.** It was meant to work like this:

1. In a match press **Select** and choose ADVICE. Your trainer (Chris Evert or Ivan Lendl) gives you a tip. Wait until the text is complete.
2. Hold **A** on controller 2.
3. On controller 1 press **Up, Down, Left, Right, Up, Left, Down, Right**.

The trainer then says: COPYRIGHT 1989 HOMEDATA !!! Home Data is the company that is not named anywhere on the title screen.

Tried, but it did not work with the normal game. It was confirmed in the emulator after the program had been changed in two places.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F99C, RESET $FFD0, IRQ $FA69.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 3 $BADA, bank 7 $FADA. `$1C` / `$1D` = held buttons of controller 1 / 2, `$1E` = new of controller 1, `$21` = held of controller 2 one frame before. The routine also reads the adapter for four players.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The odd comparison at bank 3 $BB0F checks if an adapter for four players is connected.

### The switched-off code

The advice scene is bank 5 $A3A7. It calls $A281 (begin) at $A553 and $A292 (every frame) at $A3C5. Both routines start with `rts` ($60), so they return at once. What comes after them is complete:

- $A282: sets the step `$05A7` and the place `$05A8` to 0 and `$05A9` to the first button.
- $A293: when the text is complete (`$03AF` = 2 or more), jumps by `$05A7`: $A2B5 waits for A on controller 2 (`$21`); $A2BE compares every new press of `$1E` with the list at $A337 `08 04 02 01 08 02 04 01`, while A is held; $A2E6 starts the text at $A33F (COPYRIGHT, 1989 HOMEDATA, three times, with one, two and three exclamation marks); $A320 waits.
- A wrong button only jumps to $A281. With the `rts` taken out, that starts the code again.

Seen in MesenCE (31 December 2026): match against the first opponent in JAPAN OPEN, Select, A on ADVICE. With $A281 and $A292 changed from $60 to $EA (only in the memory of the emulator, PRG $16281 and $16292): after the eight buttons $A2E6 ran and CHRIS EVERT said COPYRIGHT 1989 HOMEDATA !!! With the unchanged game and the same buttons: her text stayed and `$05A7` = 0.

Read again on 31 December 2026: the other places are play, the menus and the board with ADVICE, RANKING, STATUS and PASSWORD. The password (bank 5 from $8B60) is only calculated; no special words were found.
