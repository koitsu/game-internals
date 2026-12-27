# World Grand-Prix - Pole to Finish (J)

World Grand-Prix - Pole to Finish (Japan).nes

- MD5: 62dc3ffa37cc206575ea9ef6f9b9dbf4
- SHA1: 91d2a491131030f5202bd8fd91477c32ab362acb
- SHA256: c70254c752a4b27f09656648583e4ba51c0080b81b81dcba1f832bd1f784783c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E91E, RESET $FF80, IRQ $E961.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E94D. Buttons in `$14`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 6 $800B: "DATA EAST"
