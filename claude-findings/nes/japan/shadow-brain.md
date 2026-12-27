# Shadow Brain (J)

Shadow Brain (Japan).nes

- MD5: c701b7d26187ae21b38b29650018605c
- SHA1: 36c2eecb60d80e83a817c67150a1494902e7fc6f
- SHA256: 12b0b40b8b2780b5989bb4a96d4c677286f4b1e88577fc710ad5aaecf7f6a603

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $FF1C, RESET $FE62, IRQ $FF66.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $BF8D. Buttons in `$13`, `$10`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
