# Street Cop (U)

Street Cop (USA).nes

- MD5: 88e4d9b33d5b44e08a2b3e707edd32ee
- SHA1: 303e9117532fa10bcf35fe63f59ef6a0d5568ebf
- SHA256: 93885152854a7b2904bdb6d179f665f6e731f0ee83f70479b92011a7635ef41c

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F942, RESET $FFD3, IRQ $FFF0.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F2AF. Buttons in `$0325`, `$0323`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The game is played on the Power Pad. The button variables that the script found are doubtful.
