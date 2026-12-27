# Hyaku no Sekai no Monogatari - The Tales on a Watery Wilderness (J)

Hyaku no Sekai no Monogatari - The Tales on a Watery Wilderness (Japan).nes

- MD5: 9a78d905e14af510649a014076e1d16f
- SHA1: f4c83bb987295e64c61f784860751a300709e22a
- SHA256: 22c51c623f614db3bc65f8e33c5e3d01380a933115285f0dfba78b91036fccda

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C17A, RESET $FFDF, IRQ $FFDF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 2 $8128. Buttons in `$24`, `$0367`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
