# SD Gundam - Gundam Wars (J)

SD Gundam - Gundam Wars (Japan) (Datach).nes

- MD5: 3baf3e821940b9d8c02068ffecb01299
- SHA1: 63d2cf284cb17060616850e45404ba76bb175526
- SHA256: db7b5863a551363245c0df770169e48180dcbd7cd908f8208c43b96b7c71e3ce

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 157, 16x16K PRG, no CHR ROM. NMI $D218, RESET $C001, IRQ $D3FE.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $D7C8. Buttons in `$40`, `$41`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
