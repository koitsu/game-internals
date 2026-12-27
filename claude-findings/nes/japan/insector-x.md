# Insector X (J)

Insector X (Japan).nes

- MD5: 1f5b943fd0cfa2b76ccb49ac09d4ef0a
- SHA1: 33a6e5eb01e1607ac84d1761f2802c4aade41c2d
- SHA256: d535a31fda106dc79aac45792c971cb0d3c9066cf6db906db29b6faf7323b7a8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 33, 8x16K PRG, 16x8K CHR. NMI $E057, RESET $E10D, IRQ $E10C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E625. Buttons in `$80`, `$94`, `$4D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
