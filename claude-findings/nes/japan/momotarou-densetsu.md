# Momotarou Densetsu (J)

Momotarou Densetsu (Japan).nes

- MD5: 637bd350bdbe2658509a3e2a863d2a0e
- SHA1: 2b3982477aa371593aea086a6e9a0c0aa0cdb9df
- SHA256: 48f8394c22f67b8c042459accaae771c8d13a92a2b70ccf5792f60523ef8fc76

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C17A, RESET $C0EA, IRQ $C1E3.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C4B1. Buttons in `$1F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
