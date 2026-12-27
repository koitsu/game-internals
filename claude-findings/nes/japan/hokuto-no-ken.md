# Hokuto no Ken (J)

Hokuto no Ken (Japan).nes

- MD5: 3c8d0ad9cd5219b3a39a9b73a241d332
- SHA1: b9dcd6b5e4defc99dba1fb155a7eab2f114b1d37
- SHA256: f2cc1d9b3ba0ce7ba69740cea4a66e68f14f1be76834f8606572c30d6d9cb665

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8E03, RESET $8106, IRQ $8E53.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $91F2. Buttons in `$02`, `$04`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
