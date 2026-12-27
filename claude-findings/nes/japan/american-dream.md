# American Dream (J)

American Dream (Japan).nes

- MD5: c55479b01bc23d24431d5d03d38ddeb9
- SHA1: c4e75c7e9af4053ef954ff6a9d8e1cd9e6d98ff0
- SHA256: 3c8d11aa4ab530673c42d3fe404c25751415ee6248c99ded2043f2ee5a01f01d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $C1DE, IRQ $C1DE.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9975, bank 6 $BB66. Buttons in `$2D`, `$2E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
