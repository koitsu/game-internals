# Kamen Rider Club (J)

Kamen Rider Club (Japan).nes

- MD5: baa6bb21807718438e3a18dbd46d5098
- SHA1: 0c253b3cf4bbd42c4453c7154ba66901341ecc8f
- SHA256: 879e65b15cdaeca860a578bba290d910a46b6db0bc4e3326f30f224c2d09ab1b

## Secrets

### Change the tint of the screen

Hold **A** on controller 2 and press **Start** on controller 1. By the code the whole picture gets a red, a green or a blue tint, one after another, and at last none. It works in one scene of the game; which one was not found out.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 70, 8x16K PRG, 16x8K CHR. NMI $F0CE, RESET $EF0D, IRQ $F1A3.

Status: **read in the code.** Nothing was run.

`$32`/`$33` held on controllers 1 and 2, `$34` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Bank 0 $B0A0 (called from $A8E2): `$33` bit 0 with Start in `$34` steps `$39` and sets the three colour bits of $2001 through `$FF` ($B0DF).
- The microphone (`$38`, bank 7 $C5DB) is a normal control: noise makes figures move on at bank 6 $82C5 and makes a wheel turn at bank 4 $95ED.
