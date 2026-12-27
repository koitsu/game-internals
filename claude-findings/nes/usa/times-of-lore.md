# Times of Lore (U)

Times of Lore (USA).nes

- MD5: df74b71af69f792f4b34e2b3390e44db
- SHA1: ca18de07cc44e38767e3c57237809fdb0aaf148a
- SHA256: 20d982b7c4511a6d9e93d5f5ec05aa1b752329327c435670d03081d8771be522

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C26B, RESET $C000, IRQ $C30B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DEF9. Buttons in `$03ED`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
