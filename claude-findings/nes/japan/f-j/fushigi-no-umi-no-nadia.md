# Fushigi no Umi no Nadia (J)

Fushigi no Umi no Nadia (Japan).nes

- MD5: 5607cf2af4d0327bf39adaa664436937
- SHA1: b530a44b9b72eb4c5b0d686dc9c359081f52fe45
- SHA256: 5dc44812222c2591663dc8751472d3d2ff850994d5d1f2920cce96ef0adefec4

## Secrets

No secret that you can use was found. The program has a soft reset of the makers with **Select + Start**, but it is switched off in the finished game.

The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $CFCC, RESET $FFD8, IRQ $E2D8.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The names and passwords, if the game has any, were not read for special words. Nothing was run.

Pad routine: the controllers are read at bank 7 $E7A2. Buttons in `$0282`, `$0283`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The word that the script found is the mark of the save RAM.

### The soft reset that is switched off

Bank 7 $D02F: only if the byte at $FFD4 of the ROM is 0, Select and Start held together (`$0282` and $0C = $0C) jump to $C558, the Reset routine. The byte is $FF.
