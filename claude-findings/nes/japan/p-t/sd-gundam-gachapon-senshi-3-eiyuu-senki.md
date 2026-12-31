# SD Gundam - Gachapon Senshi 3 - Eiyuu Senki (J)

SD Gundam - Gachapon Senshi 3 - Eiyuu Senki (Japan).nes

- MD5: 7de34ee40cb4230f88d551e4fc496523
- SHA1: 6f8104ff33ff68abac77ccade56485021920f6cb
- SHA256: ec0e9c57a927177861c42721afe93d851eb805d289c186803892916ebe664c29

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

The program still contains two test screens of the makers (a table of all tiles, and a viewer for the units). No way to open them was found.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F5B7, RESET $FE62, IRQ $F7C0.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 5 $8FE1. Buttons in `$49`, `$48`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Two test screens are left in the program, but nothing starts them: $F84C clears the screen and reads the held buttons `$3E`; A alone leads to a table of all tiles ($F865), B alone to a viewer for the units with three colours that can be changed ($FA50). No jump, call or table entry with $F84C exists. Leaving them with Start restarts the game ($FE62). $F23E compares SDG3 with `$6002`, the mark of the save RAM.
