# Geimos (J)

Geimos (Japan).nes

- MD5: 19866bb5103e3ee3d608f6df7ca44be3
- SHA1: 3dd24528516ee33af100fc76910bd4e14edb8665
- SHA256: f348e4cad5bb1432302fc6a9fd00be20893c932cb27f467d88d56798174519f4

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $B97D, RESET $B8D0, IRQ $61E3.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $BB12. Buttons in `$BE`, `$02`, `$BB`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
