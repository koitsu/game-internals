# Space Invaders (J)

Space Invaders (Japan).nes

- MD5: 3855a49039c032fcde060deaf789a600
- SHA1: 5f37a5dcac8724a12ec4d1eed3c395db98ebac7b
- SHA256: 8a85878dd6bd24627c052edaf236f0ac4ae830a485c4e6aca2e53debd173c1f6

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $83B1, RESET $8000, IRQ $843C.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 0 $C640. Held buttons in `$F2` (controller 1) and `$F3` (controller 2), the ones of the last frame in `$F4`. `$F0` is the copy for the player whose turn it is; in the demo the game makes it from random numbers ($C668).
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

These are all tests: $CBDB (Left and Right), $CC35 (A or B shoots, only when it was not held before), Start and Select on the title choose and start the game (`$C2D1`-`$C2E5`), and Start pauses (`$C43D`).

No other places that look at buttons were found, and no list of buttons.
