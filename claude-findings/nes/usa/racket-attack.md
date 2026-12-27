# Racket Attack (U)

Racket Attack (USA).nes

- MD5: 0435ff52341c92b461a75a87e4e8d2b7
- SHA1: 71ef764c72f03b98747337d8c6b5c480f7ce4a0b
- SHA256: b7f82a5dea336fac0103cd7591c1d19096b8f95a0a8e8d8f99e2a8848f70d388

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, 16x8K CHR. NMI $80AB, RESET $FFB0, IRQ $811C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $822E. Buttons in `$6B`, `$74`, `$73`, `$70`, `$71`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
