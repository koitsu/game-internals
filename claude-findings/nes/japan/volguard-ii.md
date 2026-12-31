# Volguard II (J)

Volguard II (Japan).nes

- MD5: edbe3c8180d722809c809f193630d5df
- SHA1: ba68c987c83596a435d8152c82cfbb1480e2672f
- SHA256: f4b350ea859c6aedf52dbebda253ab75bc2e511a085bd38bb32c4c1760830b9b

## Secrets

### Invincible with the name NUKENIN?

1. Choose LEVEL 2 on the title with **Select** and make a high score there. Enter the name **NUKENIN?** (with the question mark).
2. The title shows it as WINNER of LEVEL 2. Press **Select** once so that another level is shown; the game then stores the name.
3. Start a game and press **Start** for the pause.
4. On controller 1 hold **B + Select** and two directions, for example **Up + Left**; on controller 2 hold the other two, **Down + Right**. A must not be pressed.
5. Let go and press **Start** again.

The ship takes no more damage; the damage counter stays at 0.

Confirmed in the emulator, with the name put into memory by hand. Entering it as a high score was not tried.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $867F, RESET $8000, IRQ $8939.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 0 $AC49. Buttons in `$27`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Bank 0 $82D3, in the loop of the pause: the eight letters at `$07A8` (the winner of level 2) are compared with $830D, 18 1F 15 0F 18 13 18 65. Then `$27` = $F6 (both controllers together, without A and Start of the second) sets bit 7 of `$73`.
- $85E6: with that bit the damage `$C7` is set to 0 all the time. $85D0 keeps the bit when the rest of `$73` is cleared.
- $B2C0 stores the name of the level that is shown (`$07E0`) at `$07A0` + 8 times the level when Select is pressed.

### Test notes

With the name and the buttons `$73` = 80 and `$C7` stayed 0; with a wrong last letter `$73` = 00 and `$C7` went to 02 and 18 in the same places.
