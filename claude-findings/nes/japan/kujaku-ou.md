# Kujaku Ou (J)

Kujaku Ou (Japan).nes

- MD5: 8ff50ea37da5c0de89cafaaeea63b327
- SHA1: b3bb0dd1bf15662f42eab636d3e1e1b9956c5fa3
- SHA256: cb9a75cae2dc1196257006dc56d52ada1861e754e25e0da4be27123f45827b29

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $FF00, IRQ $FF00.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $D161. Buttons in `$F9`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
