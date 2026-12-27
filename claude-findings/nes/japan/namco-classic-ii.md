# Namco Classic II (J)

Namco Classic II (Japan).nes

- MD5: a3d3d345280ff9f57ac028bb0314e63e
- SHA1: 0c6fca3a305bffc5e10ba0ed3ef2e6302472e066
- SHA256: 96033356847e63132f28fce77bf5166088b1370a068e4255d9d586947a6fc73a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 19, 16x16K PRG, 32x8K CHR. NMI $FCFC, RESET $F4A3, IRQ $FFA4.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $8C90, bank 15 $E2A0. Buttons in `$16`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
