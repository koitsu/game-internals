# Donkey Kong Jr. + Jr. Lesson (J)

Donkey Kong Jr. + Jr. Lesson (Japan).nes

- MD5: a43b496272e3acf18e34f2a4e018bc9f
- SHA1: 7a78238f466c27047838f660f45c29b8e1be6597
- SHA256: cf30f535bd01cbc3690d1368beb4395d33efc9b9b75651c98f69aa08aecf258f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C53C, RESET $C4D4, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $F482. Buttons in `$15`, `$00`, `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
