# Haja no Fuuin (J)

Haja no Fuuin (Japan).nes

- MD5: 5317ac4e874e0cc3de798e361ca38865
- SHA1: 4bbcc6134edb00a92292542f3627af05daa9e257
- SHA256: ea38ae6a4767166d402b43f9d5ffce8c1723fe0e4c75094304f98f2d15d65ce0

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $ED02, RESET $FFB0, IRQ $FFB0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C44B, bank 7 $C520. Buttons in `$80`, `$89`, `$8A`, `$8B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
