# Sesame Street - ABC (U)

Sesame Street - ABC (USA).nes

- MD5: 9bf115b849fef872baf33744a4ca42c9
- SHA1: 4234cff86cf8bbc1328e0e6ded38bae33535f1d4
- SHA256: eceb5f3d492289bae6ba8e9aa4043acc5f9ab4ce3a63b447599ab468da9018f5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 2x16K PRG, 4x8K CHR. NMI $94C6, RESET $EC53, IRQ $9372.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9666. Buttons in `$1E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
