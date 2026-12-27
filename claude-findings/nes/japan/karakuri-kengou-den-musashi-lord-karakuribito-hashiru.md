# Karakuri Kengou Den Musashi Lord - Karakuribito Hashiru (J)

Karakuri Kengou Den Musashi Lord - Karakuribito Hashiru (Japan).nes

- MD5: 12b1b20df451c47badafedd38788dade
- SHA1: 2259d034de8c908c13798c960ad70a473974d3a1
- SHA256: 9b2ab8b7007cd779aba5c6367f2f91e2fba1f22e2b3eb581872e8c8da3f9f360

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F5A1, RESET $F3BF, IRQ $01FD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 4 $8035. Buttons in `$12`, `$10`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
