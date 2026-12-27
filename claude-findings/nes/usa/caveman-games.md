# Caveman Games (U)

Caveman Games (USA).nes

- MD5: bc5033d57419f0e1d56bde1b16da3cb8
- SHA1: d1731009be95b08b315796156de52fb5cf271b1c
- SHA256: 15eb2903cd894b19ae4b8c989e8766d8116a48852b80f59ea17840982d7bbb98

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $8006, RESET $FF50, IRQ $8003.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C56F. Buttons in `$0562`, `$0558`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
