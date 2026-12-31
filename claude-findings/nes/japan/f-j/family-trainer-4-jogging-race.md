# Family Trainer 4 - Jogging Race (J)

Family Trainer 4 - Jogging Race (Japan).nes

- MD5: 948a5d29b7046fb057a7f6ba37a8ef29
- SHA1: f5a5ba75c7379470b1765398b1493cf913e88bcf
- SHA256: 2feb371ff905d7ea49529defaf150a4c9577180da346d6f639eee2885882c0db

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 16x8K CHR. NMI $CE00, RESET $CCE0, IRQ $CE48.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0416` held, `$041B` keeps a button from counting twice; the mat is in `$0418`-`$041A`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All tests of the controller go through $D907 and $D943, which look at one button at a time (table at $D965), and Start at $CE65.
