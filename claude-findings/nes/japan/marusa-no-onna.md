# Marusa no Onna (J)

Marusa no Onna (Japan).nes

- MD5: 7bbf1c410ea57d53824202ff6bc8cac6
- SHA1: 4236b5c02cb2b61cf745a07074af48bf787acaab
- SHA256: e731872898fa66afeca1a22d85f287a38a79f1e073e4c21260bdb3eea07dfdb6

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F8A5, RESET $FFE8, IRQ $FFE8.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 5 $B23B. Buttons in `$36`, `$32`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
