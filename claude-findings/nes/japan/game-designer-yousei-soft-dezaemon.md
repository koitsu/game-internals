# Game Designer Yousei Soft - Dezaemon (J)

Game Designer Yousei Soft - Dezaemon (Japan).nes

- MD5: 38422e73476ccacd221a7cef234b0535
- SHA1: 854a1dc7b2bbf948fb52f6fa861835595ab0c858
- SHA256: d443b880a1765c88253b6e7750d60be2e82d047c63bcd30466a60f536d9a9ac5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $E06A, RESET $E000, IRQ $E0C2.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E373. Buttons in `$0B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
