# Frankenstein - The Monster Returns (U)

Frankenstein - The Monster Returns (USA).nes

- MD5: 97333dcb2b74f3f7e2b250a49ad8a197
- SHA1: ed5e7eaa549707795fc3d1bcfc4d2595d327ebbe
- SHA256: e3710a674d45cba0c0bb2f6b9972ad6826246273bd2166b57abe3138949d8bae

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C001, RESET $FFD8, IRQ $C004.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D122. Buttons in `$38`, `$3C`, `$3D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
