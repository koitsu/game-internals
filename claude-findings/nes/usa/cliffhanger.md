# Cliffhanger (U)

Cliffhanger (USA).nes

- MD5: 609c99c9ae2d5cdf9d3c2611392bdeaa
- SHA1: baf3eb3f0587013a9dd739df4783059371f494d8
- SHA256: 1db9ee9eb9db40392dfe191a2cd903b9e29cb687328ddb1469e6fcc40253e0c4

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FF97, IRQ $C14A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DFCE. Buttons in `$0551`, `$08`, `$04`, `$09`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
