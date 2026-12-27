# Kamen Rider Club (J)

Kamen Rider Club (Japan).nes

- MD5: baa6bb21807718438e3a18dbd46d5098
- SHA1: 0c253b3cf4bbd42c4453c7154ba66901341ecc8f
- SHA256: 879e65b15cdaeca860a578bba290d910a46b6db0bc4e3326f30f224c2d09ab1b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 70, 8x16K PRG, 16x8K CHR. NMI $F0CE, RESET $EF0D, IRQ $F1A3.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C5DB, bank 7 $C686. Buttons in `$32`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
