# Sangokushi - Chuugen no Hasha (J)

Sangokushi - Chuugen no Hasha (Japan).nes

- MD5: b6937cb23d3db29ab0d2817da61b4408
- SHA1: e1ca2cf111b7a86880b056785c07e480d2486aaf
- SHA256: 051d81d5fa74b09a8df0015ec55f38fd74bfdcb9d8a3f17ea3dcaaabab582db2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $FA7C, RESET $E000, IRQ $FB12.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E869, bank 7 $F8EF. Buttons in `$41`, `$43`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
