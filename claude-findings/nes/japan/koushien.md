# Koushien (J)

Koushien (Japan).nes

- MD5: 2578d0b5dcc82d41c4562911e490dc07
- SHA1: e53dd959b0bba26fa0ba671c07f221e1e718b8d3
- SHA256: 3b5652e3a1c5ed2cb7f23515b76394b114d16679d005d5cf0e83c1b93fa25e57

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CCAD, RESET $CA34, IRQ $CD1E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CE42. Buttons in `$96`, `$97`, `$92`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
