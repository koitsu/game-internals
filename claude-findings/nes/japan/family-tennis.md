# Family Tennis (J)

Family Tennis (Japan).nes

- MD5: bd442e6600a2a67305aa6d37a53aefb6
- SHA1: 85cd8107b7c2f00934aaa76c00d0c5fc890a98c2
- SHA256: fcda2f7e9e610286ba5845b78d97caa0ebcb54c14f576f6289e2093edd36c8d2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 4x16K PRG, 8x8K CHR. NMI $F424, RESET $F368, IRQ $F368.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9115. Buttons in `$70`, `$71`, `$1C`, `$1D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
