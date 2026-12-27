# Overlord (U)

Overlord (USA).nes

- MD5: 71a8f9413d9512f1d3e460694c138a23
- SHA1: 3b19633726dd83f7290cfb4c140249bbf69e1fbe
- SHA256: e531bb2f88870c328708decc2eb687ff064a44749208767bbf3bdab8363bccf9

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C5F3, RESET $FFB0, IRQ $FFDB.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 14 $907B. Buttons in `$05`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
