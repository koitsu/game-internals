# Rokudenashi Blues (J)

Rokudenashi Blues (Japan).nes

- MD5: a261eb50fa38ee9382d2cf0fffff26c6
- SHA1: 8abcb1e4747aad1098085685f5593488a3679eab
- SHA256: 3b809ae066ecd053f353e61f5576a5a18ad95971995d6e25b5e08ecb333ac803

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 16, 16x16K PRG, 32x8K CHR. NMI $CA00, RESET $C2D4, IRQ $CC1C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C797. Buttons in `$22`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
