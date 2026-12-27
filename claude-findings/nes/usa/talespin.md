# TaleSpin (U)

TaleSpin (USA).nes

- MD5: 408907e55a9a61f5d8397e87fa8c3696
- SHA1: 4e165e55d1d630532d006d527a22c2ab52b04eea
- SHA256: 3a705f991ef55d69a462ff55d60cb1eaf39f4c5b5e073b7564df540d96b1bcf2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FFE0, IRQ $FFE0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C16D. Buttons in `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
