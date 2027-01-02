# Family Trainer 10 - Rairai Kyonsees (J)

Family Trainer 10 - Rairai Kyonsees (Japan).nes

- MD5: 5411b2497701e1a6027dd866fd2436e8
- SHA1: 7d40fc8cfbf9c61737beddbc65b75598c84cad7d
- SHA256: 5f74790ba02d8886d2b641e166f6f2e8bd76c5d936bd80139869cb45379bae7b

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8068, RESET $8000, IRQ $812C.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routines: bank 0 $BA42 for the controller (new buttons in A, turned into `$48`), bank 1 $C091 for the mat.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The game reads the mat into `$7E`-`$80` (one row each) at bank 1 $C091 and turns it into a number for the step. Seven places use this number.

The controller is used in one place only (bank 0 $80CB): Start for the pause (`$AA`). Another piece, bank 0 $8141, would end the pause with Select, but we found no place that calls it. Everything else is done with the feet, and no place wants a list of steps in a fixed order that is not shown.

Reset looks at no buttons. There are no names or passwords.
