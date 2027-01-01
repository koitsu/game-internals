# Wagyan Land 3 (J)

Wagyan Land 3 (Japan).nes

- MD5: 7ceecc2d35e235f746b612dcd87ba44f
- SHA1: 26d948027274172c902f6a3c89aeab90c9c64754
- SHA256: 6cb60a6e17dde12704a1d72d86b3894b3d9e9cc3a2a0d08f603946d6ff381c1d

## Secrets

None found. All places where the game looks at the buttons were read in the code, and so were Reset and the check of the passwords. Nothing was tried in the emulator.

- The three codes on the title of the first Wagyan Land are not in this game.
- The passwords have no special words.
- The program still contains a stage select, a sound test, a slow motion and an "enemies do no harm" switch of the makers. Nothing in the finished game opens them.

## Technical details

Mapper 210, 16x16K PRG, 32x8K CHR. NMI $E699, RESET $E1A3, IRQ $E699.

Status: **from code: all places that look at the buttons were read; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $E4C1. Buttons in `$06`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The menu program in bank 13 has nine steps (table $A011, number in `$61`). Step 8 (13:$813C) is a stage select: `$0122` from 0 to 41 hex, Up and Down one step, Left and Right ten steps, A or Start starts. Step 5 (13:$8301) plays the sound with the number `$7F`. No place that sets `$61` to 5 or 8 in this menu was found; the password check at $82AA leads only to step 7.

Switched-off tools: in the pause (15:$E231, Start, `$012B`) Select on controller 1 would show one picture every 8 frames, and B on controller 2 would switch `$64` (read at 15:$CF6D, $D149, $D154, $D26F and $D7C8). Both need `$63`. Only the routine 15:$E2C1 sets `$63` (B on controller 2 while controller 1 holds Select), and nothing calls it. Nothing calls 15:$EB53 either (a number editor for controller 2).

The password check (15:$F500-$F6E2) looks only at a checksum and at limits.
