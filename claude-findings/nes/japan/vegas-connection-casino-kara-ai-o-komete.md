# Vegas Connection - Casino kara Ai o Komete (J)

Vegas Connection - Casino kara Ai o Komete (Japan).nes

- MD5: c5b9588bf1d1914274644ef1e857421a
- SHA1: a6cc86bcf8e1d7c024e0b93e9decd6875fbb66c9
- SHA256: c030660ea7313b8b79d070f8c1cfb6df802d3309d79741f697a290fccea62c9c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C006, RESET $FF81, IRQ $FF80.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $A8DB, bank 15 $C39A. Buttons in `$16`, `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
