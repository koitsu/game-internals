# Chou Fuyuu Yousai - Exed Exes (J)

Chou Fuyuu Yousai - Exed Exes (Japan).nes

- MD5: ce5cec9af45a4ddedc51d70d369cf325
- SHA1: f2b7e53ed0a29691e3d3294f69a00d0308877494
- SHA256: 2d6dc30809c17f7226031b10e267e8e1d47a53087b9a281a56a8e48cf5be64a2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $80B1, RESET $8000, IRQ $E6BF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $821E. Buttons in `$07DB`, `$48`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
