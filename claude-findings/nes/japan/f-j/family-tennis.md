# Family Tennis (J)

Family Tennis (Japan).nes

- MD5: bd442e6600a2a67305aa6d37a53aefb6
- SHA1: 85cd8107b7c2f00934aaa76c00d0c5fc890a98c2
- SHA256: fcda2f7e9e610286ba5845b78d97caa0ebcb54c14f576f6289e2093edd36c8d2

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 206, 4x16K PRG, 8x8K CHR. NMI $F424, RESET $F368, IRQ $F368.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 0 $910A (the game sees this part at $B000 and up). Held buttons in `$18` and `$19`, new ones in `$1A` and `$1B`. Then every button gets its own variable: `$30` to `$3F` for controller 1 and `$40` to `$4F` for controller 2, in the order Right, Left, Down, Up, Start, Select, B, A; the even ones are new presses.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The text COPYRIGHT 1987 is compared with the memory at Reset, to tell a reset from a power-on.

- Menus: Select and the directions choose, A or Start goes on. Nothing wants several buttons; most places only add the variables, so that any of them will do.
- Password of the tournament (bank 0 $9366): four words of three letters with two marks between them, out of three lists of 16 words, and a check sum. Every password that fits gives two players and a round from 1 to 5. None is special.
- Bank 2 $9F26 is a leftover of the makers: with the directions of controller 2 it would change an address and show what is in the memory there. We found no place that calls it.
