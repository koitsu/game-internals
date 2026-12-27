# SD Gundam - Gachapon Senshi 5 - Battle of Universal Century (J)

SD Gundam - Gachapon Senshi 5 - Battle of Universal Century (Japan).nes

- MD5: f8c8247001daaec6570dcfefd9ecb67f
- SHA1: f696fa3df3ca999b9166520cab07460c403847b6
- SHA256: 4fc5ceec21a8dbb4d2508d34749892067e4f4ab3466a743876b90b15e4e1d416

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $EABE, RESET $FE25, IRQ $ED54.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 5 $B340. Buttons in `$72`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $F615: "SDG5 "
