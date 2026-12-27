# Kero Kero Keroppi no Daibouken (J)

Kero Kero Keroppi no Daibouken (Japan).nes

- MD5: 5b4ad5163d43facfbf3b350295de7b3c
- SHA1: 6a4c9e5e79e0cbc117b7d49e2e02bc4cd9dc3d7e
- SHA256: d1616dcae57759058fd8dde39d07433d446fca1d00aa04a817f9347711e0a13b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $A2A5, RESET $A96B, IRQ $AA8C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $A32B. Buttons in `$6A`, `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
