# Fighting Golf (J)

Fighting Golf (Japan).nes

- MD5: 20fe23d3be4116691cbba39b7a371f04
- SHA1: 32a90cfa0d6b3c58309a11d307761a4189ee894e
- SHA256: 80def3c06cbe3d74bc08a55cee493e651b89b2e7ff3c6517fca9fae316381090

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C079, RESET $C000, IRQ $C0B7.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C14C. Buttons in `$1E`, `$1A`, `$C3`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
