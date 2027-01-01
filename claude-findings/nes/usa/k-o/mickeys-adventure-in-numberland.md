# Mickey's Adventure in Numberland (U)

Mickey's Adventure in Numberland (USA).nes

- MD5: 68e9b8fe724e50db7747683758abc936
- SHA1: 666a2495993bf2fae4ab0ff399e2c53ed6fd8728
- SHA256: 97d449fbc8c88a2eeeeb3a32dfa7cdaa670610965145f551ce0a31e8ee233ab1

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E091, RESET $E000, IRQ $E08E.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 7 $ECCF. Buttons in `$0389`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

One comparison is a mark in the RAM, the others check the answers to the number games.

### Read in the code

The list of screens is at bank 7 $FD07. Select in a level leaves it ($EC3E); Start is the pause ($EB0D). No test wants two buttons at once. No password was found, and Reset clears everything.
