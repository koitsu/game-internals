# SD Gundam - Gachapon Senshi 3 - Eiyuu Senki (J)

SD Gundam - Gachapon Senshi 3 - Eiyuu Senki (Japan).nes

- MD5: 7de34ee40cb4230f88d551e4fc496523
- SHA1: 6f8104ff33ff68abac77ccade56485021920f6cb
- SHA256: ec0e9c57a927177861c42721afe93d851eb805d289c186803892916ebe664c29

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F5B7, RESET $FE62, IRQ $F7C0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 5 $8FE1. Buttons in `$49`, `$48`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $F23E: "SDG3 "
