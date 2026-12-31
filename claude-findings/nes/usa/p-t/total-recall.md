# Total Recall (U)

Total Recall (USA).nes

- MD5: f7636e694eaa0b8c5c99b6bce29a76e1
- SHA1: fabbb3de50a9dfe49d657a9d1746fc0f8034925c
- SHA256: 3c264fc64be9b677c6bdf14ad023c1caebf617b91785f3a8c50c51caad5d5ecb

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C093, RESET $C196, IRQ $C182.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C087. Buttons in `$33`, `$20`, `$54`, `$35`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Buttons: `$20`.
