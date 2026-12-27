# Namco Classic (J)

Namco Classic (Japan).nes

- MD5: f6a4bc41da9e9a993c4c355b4f5786f5
- SHA1: 7f7bb2538747e26d22006774a08577f0699000d0
- SHA256: 01b84c20bc935d3d100ca0ba25ad7ab7c9945255669d6f3a0c4dda46c6cd8c1a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 19, 16x16K PRG, 32x8K CHR. NMI $FCA6, RESET $F3FD, IRQ $FFC5.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $E0EE. Buttons in `$14`, `$16`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
