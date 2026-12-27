# Mighty Bomb Jack (U)

Mighty Bomb Jack (USA).nes

- MD5: bc4b51bfc957e84ad14981f1e3871d96
- SHA1: ef82f282c4516e8fc92dbea376015aeb5c1239e6
- SHA256: fc7c799d49a7c82ee3a7559b7fde039a3f9a9055a2fff7997edacb59c6ecc47a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8073, RESET $8000, IRQ $8073.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $880E. Buttons in `$0308`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
