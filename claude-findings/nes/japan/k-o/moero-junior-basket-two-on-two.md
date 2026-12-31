# Moero!! Junior Basket - Two on Two (J)

Moero!! Junior Basket - Two on Two (Japan).nes

- MD5: 199614724452ac0365374a4908293003
- SHA1: daa1799a41bb3e31a9c8dbd1e37095cd3ae3fe68
- SHA256: 595c2b932e1bf7945d2052314db7d3babf0ef868e16d65c1163d1176b363a37d

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 75, 8x16K PRG, 16x8K CHR. NMI $E13C, RESET $FFD0, IRQ $E17D.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E18A. Buttons in `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
