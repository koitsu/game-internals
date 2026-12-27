# Touhou Kenbun Roku (J)

Touhou Kenbun Roku (Japan).nes

- MD5: cf89ce8c4db5ca595b67d2a3aa4a0d1a
- SHA1: 942da4536b30c368184be5b0094f397c101fcf2d
- SHA256: 120d406ff4a987d3acb0aacfdb8fdba6224a6508d8f66b79a171bf45cbca1848

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C046, RESET $BFD0, IRQ $C08B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C373. Buttons in `$00`, `$04`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
