# Dragon Ball Z II - Gekishin Freeza!! (J)

Dragon Ball Z II - Gekishin Freeza!! (Japan) (Rev 1).nes

- MD5: 0460dc99c8de4b5146291f3a2310fd87
- SHA1: 661cd5892281ace89403a673e8657daef60fdf09
- SHA256: edd7f6a4707e8ce797bec6dc8c28249b66c2a249ef8474d63a0398f66098dfc9

Dragon Ball Z II - Gekishin Freeza!! (Japan).nes

- MD5: c34a6d7d8c819c972cf76dd0848b5016
- SHA1: d12fdf30bf6cf58f9f546ed61cfdf3714d215a88
- SHA256: f0569ec8cb1eb8140aa2465e5ce1319f41b8c81c98ff56556e8f543f31942713

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 16, 16x16K PRG, 32x8K CHR. NMI $CB3B, RESET $CA9A, IRQ $CBE5.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 2 $8DDC, bank 2 $972E. Buttons in `$3D`, `$3B`, `$3E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 16, 16x16K PRG, 32x8K CHR. NMI $CB3B, RESET $CA9A, IRQ $CBE5.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Dragon Ball Z II - Gekishin Freeza!! (Japan) (Rev 1).nes`.
