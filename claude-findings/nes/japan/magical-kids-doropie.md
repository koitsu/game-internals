# Magical Kid's Doropie (J)

Magical Kid's Doropie (Japan).nes

- MD5: e0975b14fd1ab4d1414b698b366fdd86
- SHA1: 0b04eeb57e5a9992ce233900af9698aad12a5cb5
- SHA256: e7c05d78684879d2c7802ddff736b1534c9b9dfe9ab9aaa8ed4b752eaa6fff37

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E11B, RESET $E100, IRQ $E180.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $A39B, bank 7 $C1D4. Buttons in `$0380`, `$50`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
