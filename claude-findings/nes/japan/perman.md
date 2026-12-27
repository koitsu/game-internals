# Perman (J)

Perman (Japan).nes

- MD5: 1b9f650a256e13eca0a4c12603a3c58e
- SHA1: 2d3293b8ae2ff4ef0eced2cbd88e5cec7ed189ff
- SHA256: f159eaa1756b3f007595b54b090d2cd806040a9a52e241459c6d20600d5345cc

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 32, 8x16K PRG, 16x8K CHR. NMI $EF26, RESET $EE2C, IRQ $EE2C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F462. Buttons in `$DD`, `$01A2`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
