# Target - Renegade (U)

Target - Renegade (USA).nes

- MD5: 772a08465bd10363e7d23e9344da5718
- SHA1: 257d4a88c03ea3ed373c7e188cdae981a26ed00b
- SHA256: 0c61a80dfcaacfa2b36a4f89ae9fa185b10a823fdca585aa8d23978191546265

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $07FD, RESET $FF00, IRQ $FFA6.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $F1DF. Only controller 1 is read. Each button has its own byte, in which bit 7 is now and bit 6 the time before: `$81` Right, `$82` Left, `$83` Down, `$84` Up, `$85` Start, `$86` Select, `$87` B, `$88` A.

The comparison at bank 3 $8A85 is between the score and the high score.

The uses are walking, hitting, jumping, Start for the pause (bank 0 $ADBD) and the pages, and the letters of the name (bank 3 $8DA8). Select is never tested. The name is not compared with any other.
