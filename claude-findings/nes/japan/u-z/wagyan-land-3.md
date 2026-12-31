# Wagyan Land 3 (J)

Wagyan Land 3 (Japan).nes

- MD5: 7ceecc2d35e235f746b612dcd87ba44f
- SHA1: 26d948027274172c902f6a3c89aeab90c9c64754
- SHA256: 6cb60a6e17dde12704a1d72d86b3894b3d9e9cc3a2a0d08f603946d6ff381c1d

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

The program still contains a stage select and a sound test of the makers. No way to open them was found.

## Technical details

Mapper 210, 16x16K PRG, 32x8K CHR. NMI $E699, RESET $E1A3, IRQ $E699.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $E4C1. Buttons in `$06`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The menu program in bank 13 has nine steps (table $A011, number in `$61`). Step 8 (13:$813C) is a stage select: `$0122` from 0 to 41 hex, Up and Down one step, Left and Right ten steps, A or Start starts. Step 5 (13:$8301) plays the sound with the number `$7F`. No place that sets `$61` to 5 or 8 in this menu was found; the password check at $82AA leads only to step 7.
