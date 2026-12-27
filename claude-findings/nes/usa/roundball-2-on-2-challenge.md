# Roundball - 2-on-2 Challenge (U)

Roundball - 2-on-2 Challenge (USA).nes

- MD5: ba468562f172a28ab6bb74dd1f7e29cf
- SHA1: eb23642fd7edd4916fc61a1f9ae8c16b36f0f950
- SHA256: 570da4e543e7887cd0416e5a0d05f55b021e965d84725d60fd69bd2e6fb5c29d

## Secrets

No secret was found. The places where the game looks at the buttons were read by hand. In the pause, **Select** turns the music on and off.

Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $EAB0, RESET $E005, IRQ $E73D.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $FBA2.

### Result: not checked

The open points were read by hand later; see the end of this file.

The scan did not find where this game keeps the buttons, so nothing can be said about secret codes. The code has to be read by hand.

### Buttons, read by hand

Correction: the button variables are known now. `$04B0`-`$04B3` are the buttons of the four players, new presses come from bank 7 $FBCF. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- Pause, bank 0 $88DD: a check for A+B. Both results go to the same place, so it does nothing.
- Pause, bank 0 $8927: Select turns the music (`$6001`) on or off. The settings are in `$6002`-`$6009`.
