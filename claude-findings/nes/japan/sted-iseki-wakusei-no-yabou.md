# STED - Iseki Wakusei no Yabou (J)

STED - Iseki Wakusei no Yabou (Japan).nes

- MD5: 763a622cef50884dc7135dc7d3d6e6ee
- SHA1: 221586bd1270da6e1b6b9cbd9b8c66af1999abbb
- SHA256: 380b3fd55af800cc2b5332f4dc0dc774f054afdac91068e6c633542886427ca3

## Secrets

### Erase the saved data

**Warning: this destroys the saved data on the cartridge.**

Hold **A + B** on controller 1 while you switch the console on or press **Reset**.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C27E, RESET $C026, IRQ $FFFF.

Status: **from code.** Nothing was run.

Buttons: `$2F` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Erase

Bank 0 $B979 `lda $2F; and #$03; cmp #$03`: clears $6700-$6FFF.

### Leftover

Single steps and a debug display, bank 7 $C3D2, with the button mask 0.
