# Star Gate (J)

Star Gate (Japan).nes

- MD5: 4f96a26d4c2bcf2fd2bfc27fcf8a6b6c
- SHA1: b048f540642399aa0679e049b76640c91e9a3152
- SHA256: af827734c3b05aa923c997d441524bd43f718f1bae703107b31a130a5041d861

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $D000, RESET $CAFA, IRQ $CAFA.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 0 $C45D. Held buttons in `$19` (controller 1) and `$1A` (controller 2). `$1B` and `$1C` are the same, but there A counts only when it is new.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- $D199 and $D1C1: Start and Select in the demo. $D76F: Select changes the line on the title.
- $D474: the demo puts its own buttons from the table at $CA7A into `$19`, and keeps only the real Start and Select.
- $D747: Start for the pause.
- $DB6F: B for the smart bomb, $EBD4: A for the shot, $EB2C and $EB49: the directions. $EE37 reads Left and Right.

In the American version the title reads Up and Down too ($D218). Here only Select moves the line.

This is the Japanese version of Defender II. The hidden signature of its programmer (`usa/a-e/defender-ii.md`) was looked for here with a text search and not found.
