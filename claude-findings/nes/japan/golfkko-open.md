# Golfkko Open (J)

Golfkko Open (Japan).nes

- MD5: c26c95f0a89faec063c137c4950fcfb6
- SHA1: 89eadce251de53273ddff840bb52707b18ae47a7
- SHA256: e39937da56e1c5a345e1ec64ee3a8b1984a46855dfcc7c091489246b6e344c9d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 33, 8x16K PRG, 32x8K CHR. NMI $C0A8, RESET $C000, IRQ $C13E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 6 $BCE1. Buttons in `$39`, `$00`, `$DB`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
