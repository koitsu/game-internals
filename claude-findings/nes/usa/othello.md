# Othello (U)

Othello (USA).nes

- MD5: 1e217e1d6a886835cf16456ee2ebe10a
- SHA1: 8d81ec749bdf987841c944e7e4c9465a252579f0
- SHA256: 583b601310d6b9bc5ef18969118991f763d17a9a6e2d78047018f31d6cb7cc91

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $D6B4, RESET $8000, IRQ $804E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $D976. Buttons in `$06`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
