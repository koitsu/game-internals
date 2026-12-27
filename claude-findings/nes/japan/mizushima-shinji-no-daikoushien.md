# Mizushima Shinji no Daikoushien (J)

Mizushima Shinji no Daikoushien (Japan).nes

- MD5: 00ecdb10911900b3cedbf77a14fc3c4a
- SHA1: e692b7d11b908a5a71a5fb28713002ff1e9f83b6
- SHA256: f480e33ec3a131a64ee58864e2d117401d629e7d85814ebbff65c689146fe757

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $E86B, RESET $FFD8, IRQ $E889.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $F172. Buttons in `$0A`, `$34`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
