# Karaoke Studio (J)

Karaoke Studio (Japan).nes

- MD5: 8419ed18c937a437a5da5bb1f5f1fdb6
- SHA1: c666dd2df23a2d70948fee0434bd243e8b2c87ff
- SHA256: d478c1262dae3079ee34574d61b6ceb55ac7093f358af2b4e2bdd6a9ce950b01

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 188, 8x16K PRG, no CHR ROM. NMI $C2DC, RESET $C1BA, IRQ $C311.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $ED38. Buttons in `$2D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
