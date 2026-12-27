# Otaku no Seiza - An Adventure in the Otaku Galaxy (J)

Otaku no Seiza - An Adventure in the Otaku Galaxy (Japan).nes

- MD5: a277e0c877106b9f2a5047551a3d3c85
- SHA1: f6ca2f7dbcc3ae119a68acc41207a9ad875de524
- SHA256: bc2a7767750fce2ac15bb37423fa482e84c4d5b39cab5d622d8a254238b5e3fb

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $CD94, RESET $FFD8, IRQ $E2BC.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $EBEF. Buttons in `$0302`, `$0303`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
