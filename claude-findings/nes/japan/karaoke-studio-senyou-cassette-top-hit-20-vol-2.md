# Karaoke Studio Senyou Cassette - Top Hit 20 Vol. 2 (J)

Karaoke Studio Senyou Cassette - Top Hit 20 Vol. 2 (Japan).nes

- MD5: 64b80675cc5969614fe3f73598fa535e
- SHA1: 26ef83bc245684e0392343172e06c1647d43f235
- SHA256: 04e4e17e1186df4712d95554ef4bd74c0cbae6d67951fc54db59940b2ac55c37

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 188, 16x16K PRG, no CHR ROM. NMI $FFFF, RESET $FFFF, IRQ $FFFF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $AD38. Buttons in `$2D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
