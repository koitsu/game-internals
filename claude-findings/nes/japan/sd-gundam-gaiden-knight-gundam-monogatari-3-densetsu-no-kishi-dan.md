# SD Gundam Gaiden - Knight Gundam Monogatari 3 - Densetsu no Kishi Dan (J)

SD Gundam Gaiden - Knight Gundam Monogatari 3 - Densetsu no Kishi Dan (Japan).nes

- MD5: 4a9d89831f4db1513b25f4651efa3ee1
- SHA1: a8877f63d9d6bc01b244d0afe61ef028da3ef36e
- SHA256: fa793f1153719a8950a3be187f9a6fad7ccaa2c59ee923d08d93c50b3fb221d7

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 16, 16x16K PRG, 32x8K CHR. NMI $CD56, RESET $C628, IRQ $CF97.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $CAFF. Buttons in `$22`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 8 $AA49: "SDG3"
