# Burai Fighter (J)

Burai Fighter (Japan).nes

- MD5: 53b08e662284f7b0531fb4161f17c0f6
- SHA1: e09768f6c23d379b2ab8907303a4896112aca0d6
- SHA256: b419c600638f3b0eaff730bcb7d4fb3816e016cfe95679d08281e496c9360e07

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 2x16K PRG, 4x8K CHR. NMI $F99C, RESET $F8E2, IRQ $FC94.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $FC87. Buttons in `$3D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
