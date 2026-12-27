# Ferrari (J)

Ferrari (Japan).nes

- MD5: ea6b563b3a9f7f8d2b9e0e77e56af24b
- SHA1: daf052719863451bf90573ff5350141418fda3ea
- SHA256: 1f735aab412bc2c29eddd8d35132a58d35594672bb71fa0b6791fdc9e4465ae3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $0104, RESET $C000, IRQ $0314.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 2 $AC4E, bank 4 $A95D. Buttons in `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
