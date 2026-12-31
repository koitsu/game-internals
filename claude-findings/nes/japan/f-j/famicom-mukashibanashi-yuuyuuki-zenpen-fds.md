# Famicom Mukashibanashi - Yuuyuuki - Zenpen (J) (disk)

Famicom Mukashibanashi - Yuuyuuki - Zenpen (Japan).fds

- MD5: d942eca91b4a392eeb0c68389362d55d
- SHA1: 49229e16f265d40903bcfbc9136d6815c539053e
- SHA256: bf5622f51e2f5c754c115477e566f523fa6cac677efef62e4b7664769d53ea31

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at file 3 $65A4. Buttons in `$1E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison at file 4 $6FBE checks the answer to a puzzle in the story.
