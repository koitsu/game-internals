# Dragon Buster II - Yami no Fuuin (J)

Dragon Buster II - Yami no Fuuin (Japan).nes

- MD5: de2802b739d7a1b683d61e6b7246a225
- SHA1: 6deb1223143299d0c1961d64507e6a71ac4e095d
- SHA256: 8704317c8a4595ebe5511fecb16371213252ed1490f74e95af75925cd90df34c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $C3C2, RESET $C001, IRQ $C63B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C866. Buttons in `$64`, `$66`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
