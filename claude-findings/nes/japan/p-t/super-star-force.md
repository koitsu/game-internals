# Super Star Force (J)

Super Star Force (Japan).nes

- MD5: 8c866fbeb5aa63ec94d4a4f38284c837
- SHA1: 1b168b514a1291ede70d11ace81a38db121727f2
- SHA256: 2a72925ccb71d4a56ce5b8bc805fe08bf85925570996e46648963598a8c1eb46

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C07A, RESET $C012, IRQ $C07A.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

The controllers are read at bank 7 `$C0E4`: `$40` held, `$41` held one picture before, `$47` held in both. $EE66 tells if a button is new. Controller 2 is not read. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- Bank 7 $C305 and $C3C3: Start on the title and after it.
- Bank 7 $C4BD: Select for the other screen, $C4D2: Start for the pause.
- Bank 7 $C708 and $C76D: the directions. $C8A3: A for the shots, with a longer or shorter time between them from the table at $CFDC.
- Bank 7 $DA09, $DB2E and $EAF0: B.
- Bank 7 $E8DC and $E989: A, B, Left and Right in the shop and its lists.

The text "THESE SECRET" (bank 3 and bank 5 `$A7F3`) is the end of a story text ("TO REVEAL THESE SECRET"); no button code that leads to it was found. The code of the first Star Force (`japan/p-t/star-force.md`) was not found here.
