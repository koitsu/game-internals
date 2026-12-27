# Pictionary - The Game of Video Quick Draw (U)

Pictionary - The Game of Video Quick Draw (USA).nes

- MD5: a369acf0e8c1e3e27695bc8931975425
- SHA1: 401d90271c89014e4d7473725385a62a512c988d
- SHA256: 221fe616edf6d85d8605e3a5ee5e23a9e14c14055b78d1e2e6297eb6cb37c910

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $07FD, RESET $FF00, IRQ $C239.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $AD77. Buttons in `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
