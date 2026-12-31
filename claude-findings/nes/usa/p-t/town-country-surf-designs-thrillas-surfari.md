# Town & Country Surf Designs - Thrilla's Surfari (U)

Town & Country Surf Designs - Thrilla's Surfari (USA).nes

- MD5: fbfb496f4444bf2cd82d9e16712628eb
- SHA1: 109a918df6b44a4aaf022dacef3b2ab5dad64fac
- SHA256: a1f07446494b040bc907fc28b7611b0331134e3f94a54ed3df8fdbf45f7f05ac

## Secrets

### Skip levels

1. On the title screen press **Left, Up, Right, Up, Right, Down, A**. A sound plays.
2. Start the game.
3. Press **Select** during play to go to the next level.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $FF80, IRQ $C003.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C214. new `$5D`, held `$59`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: Select skips ahead

On the title screen press **Left, Up, Right, Up, Right, Down, A** (bank 0 $A96E, table $A99B). `$0C` = $FF and a sound plays.
Then in play **Select** clears the objects and sets the game to begin a new part ($CA4D: `$12` = 1, `$07` = 0). From code only this looks like a **stage skip**.

Seen in MesenCE (26 December 2026): it is a **stage skip**. Enter the code on the title screen (`$0C` becomes $FF). In play, Select then went from level 1-1 to 1-2 "MORE JUNGLE" and from there to 1-3 "THE RIVER", with 5 lives still left. Without the code Select does nothing.
