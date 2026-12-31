# L'Empereur (J)

Empereur, L' (Japan).nes

- MD5: 8b63990edae3bbe8268f85e10234a233
- SHA1: 35120c12d77e032a0aa31b7959d951347dbfd00c
- SHA256: 820b2d02fae66f9a3cae5782c294c3e698d9c9145e1c6d4e02d9f5a7e4f75261

## Secrets

No secret button code was found in the part of the game that was read. Most of the game is written in a script language, and those scripts were not read. The game was not run to look for more.

## Technical details

Mapper 5, 16x16K PRG, 16x8K CHR. NMI $F64C, RESET $F500, IRQ $FF42.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 15 $FA05. `$9C` holds the buttons.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

Most of the game is written in Koei's own script code, as in the American version ([lempereur.md](../../usa/k-o/lempereur.md)). In the machine code I found
only normal menu buttons. I did not read the scripts.
