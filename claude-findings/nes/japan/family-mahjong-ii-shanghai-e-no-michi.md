# Family Mahjong II - Shanghai e no Michi (J)

Family Mahjong II - Shanghai e no Michi (Japan).nes

- MD5: 815532513ebcd02ceb6aa9b22d10e4ac
- SHA1: 1771d2e1c1d59482ff7d506276b1d6bb6917010a
- SHA256: 8a071c1c0acf3d3893033ef5cc22cd98a56dedfe48bd50810c14a3ca9a7f10f1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $F300, RESET $F48A, IRQ $F48A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F514. Buttons in `$08`, `$09`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
