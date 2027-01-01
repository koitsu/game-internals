# Sanrio Carnival 2 (J)

Sanrio Carnival 2 (Japan).nes

- MD5: 55846d03b532463464203b852e405d24
- SHA1: 7eb4107f2000d644c5dc107e9173a9512cd2049f
- SHA256: 9703e8e7791e1d9db77bb7c5f2086ca2ee9900c67332aea394e8137bc8d6ef2d

## Secrets

### Back to the title

Hold **A + B + Select + Start** on controller 1. The game goes back to the title at once. By the code this works at any time.

Confirmed: tried in the emulator on the STAGE page. A + B alone does nothing.

The two secrets of the first [Sanrio Carnival](sanrio-carnival.md) are not in this game.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $FCEA, RESET $FBC0, IRQ $FF46.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 1 $FF53. Buttons in `$2E`, `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

"INIT" at bank 0 $99ED is a mark in the RAM.

### The soft reset

The pad routine (bank 1 $FF47) ends with a test of the held buttons `$2E`: if they are $F0 or more (A, B, Select and Start, and any direction), it jumps to $FBC0, the Reset routine.

Seen in MesenCE (31 December 2026): on the page STAGE the four buttons brought the title. Control run with A + B only: the game went on.
