# Famicom Mukashibanashi - Yuuyuuki - Zenpen (J) (disk)

Famicom Mukashibanashi - Yuuyuuki - Zenpen (Japan).fds

- MD5: d942eca91b4a392eeb0c68389362d55d
- SHA1: 49229e16f265d40903bcfbc9136d6815c539053e
- SHA256: bf5622f51e2f5c754c115477e566f523fa6cac677efef62e4b7664769d53ea31

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: file 3 $65A0. New buttons in `$1E`, held ones in `$1C`; after a while a held button counts again and again.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison at file 4 $6FBE checks the answer to a puzzle in the story.

- The game is a list of steps (pointer `$CC`); each step has its own small routine, and those wait for A, B, Start or the directions.
- $6EEF: a page with 7 x 5 pictures, chosen with the directions and A. The choice sets one of 35 marks for the story ($6F79).
- $6FF2: a puzzle with 6 letters. The directions choose a letter, B goes to the next place, Start ends it. The step in the story holds the one right answer.
- File 4 $9F6B: Start skips this step.

No step wants several buttons together, and nothing counts presses. Controller 2 is not used.
