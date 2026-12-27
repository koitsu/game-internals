# Spartan X 2 (J)

Spartan X 2 (Japan).nes

- MD5: 3450e85e842f13fe75280122b9265f5e
- SHA1: 72cb5e3634d05547e0150650e15b0d19854a6703
- SHA256: 50bb673309277782901ad6acbfb8398f6873d0a27a3185214235ce135b1e63d3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 65, 8x16K PRG, 16x8K CHR. NMI $FCFC, RESET $FB00, IRQ $FDCA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E201. Buttons in `$25`, `$65`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
