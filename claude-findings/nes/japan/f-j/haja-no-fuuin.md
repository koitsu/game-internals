# Haja no Fuuin (J)

Haja no Fuuin (Japan).nes

- MD5: 5317ac4e874e0cc3de798e361ca38865
- SHA1: 4bbcc6134edb00a92292542f3627af05daa9e257
- SHA256: ea38ae6a4767166d402b43f9d5ffce8c1723fe0e4c75094304f98f2d15d65ce0

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $ED02, RESET $FFB0, IRQ $FFB0.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $C43B. It gives the held buttons in `$80`, which the game also uses for calculations. $C45C reads them several times until two results are the same, and turns a new button into a letter: A = $41, B = $42, Start = $54, Select = $53, and $38, $32, $34, $36 for Up, Down, Left and Right. Controller 2 is not read.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bit 2 of $4017 (bank 7 $C504 / $C51E) is not a button: it is an extra device that saves the game.

All calls of the two routines were read: bank 0 $812E to $8158 (walking, A, B and Select), $82DF (wait for a button), $B5D7 and $B700, bank 6 $80B5 and $843E, and the lists and questions in bank 7. Each wants one button. The password (bank 6 $8038 to $83B5, up to 119 letters) is not compared with a fixed word. Its check sums were not studied. Reset looks at no buttons.
