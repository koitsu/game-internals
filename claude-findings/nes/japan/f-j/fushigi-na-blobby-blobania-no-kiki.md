# Fushigi na Blobby - Blobania no Kiki (J)

Fushigi na Blobby - Blobania no Kiki (Japan).nes

- MD5: eb252d29e350c70a50d0c0615fe3b14f
- SHA1: 970134b2062ce5ced0b3e2b09b5d79f5a7d00f74
- SHA256: 3683866c9584e9c7e4f9e7c7840ec9865a626dd3c7e354a742eafc85bacbcd57

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C85F, RESET $FFBF, IRQ $C8C2.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 0 $881F. Controller 1 is read twice, and both results must be the same. Held buttons in `$15`; `$14` is the same, but with some of them switched off in some situations. Controller 2 is never read.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Start for the pause ($898E), Select to change the sweet ($8ADB, with Down backwards), B to call the blob ($893A), A to throw ($9275), the directions for walking, ladders and doors, and bank 6 $877B for the shots. Start and Select on the title are at bank 7 $C93E.

It is the same as in the American version, [A Boy and His Blob](../../usa/a-e/a-boy-and-his-blob.md): each test wants one button or a direction, except for Select with Down. No list, no counter, no password. The table at $C8F3 (used at $C905) holds waiting times of a menu, not buttons.
