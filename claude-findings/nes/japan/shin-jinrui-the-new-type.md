# Shin Jinrui - The New Type (J)

Shin Jinrui - The New Type (Japan).nes

- MD5: fbbf5268e88b00c8ce5f139263fe6424
- SHA1: 54dd7b18517c57df6336e576ef8da46c238598c8
- SHA256: a98a097b37a43ed34801bea39d002b8d4cdcb6cbf077fe487cf0b01673b3c1ea

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8093, RESET $8000, IRQ $FFF9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $83CD. Buttons in `$05`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
