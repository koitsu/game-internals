# Samsara Naga (J)

Samsara Naga (Japan).nes

- MD5: 7070117fc4a91f70e6fb237b9123f9a5
- SHA1: c7084a7b9ff91007fd76123ed0ddc724c4b3bfa6
- SHA256: ea7b0eb3e3023a41ffda476fc8a92dc1601820734419fdf6a04cde829e45cb89

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $E100, RESET $E106, IRQ $E10C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 10 $9E5E. Buttons in `$32`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
