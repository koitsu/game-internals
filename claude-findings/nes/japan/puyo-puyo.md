# Puyo Puyo (J)

Puyo Puyo (Japan).nes

- MD5: 0a2b4e9e85541b0eb09041bb1a0b8d65
- SHA1: b88ed1c09a97afaa26307888a2b815b3eb6ee69e
- SHA256: 5511d54d15e54582520b1509006c93d162992118b28731eae7acad9eac0ccbbd

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $E929, RESET $E000, IRQ $E97D.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E1F5. Buttons in `$24`, `$25`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
