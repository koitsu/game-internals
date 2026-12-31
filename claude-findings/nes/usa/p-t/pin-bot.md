# Pin Bot (U)

Pin Bot (USA).nes

- MD5: 26ea0ff1a63a8784c8642626a56b0adb
- SHA1: 9ad07bee7b4073a4165da5559d97615e73b25faa
- SHA256: 4d471e52f0e974f331c08d305e43972e5aeadccc80946ce7b231f4a8a262e043

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 119, 8x16K PRG, 8x8K CHR. NMI $FF09, RESET $FF8C, IRQ $FF38.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F76B, bank 7 $FF21. Buttons in `$0D`, `$0C`, `$0F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison is between the score and the high score.
