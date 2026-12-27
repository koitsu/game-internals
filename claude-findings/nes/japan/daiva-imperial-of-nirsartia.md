# Daiva - Imperial of Nirsartia (J)

Daiva - Imperial of Nirsartia (Japan).nes

- MD5: d6d2398db2032cb17807e2c4da77dc54
- SHA1: fbbb7107580cf0a07ba96b6a386aaadbde86a873
- SHA256: b74ec6667a6271ae88c63188c5f5b6bd5b20c0ef0e15c9498633c71f7481e0a8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C003, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C1E1. Buttons in `$34`, `$26`, `$27`, `$1C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
