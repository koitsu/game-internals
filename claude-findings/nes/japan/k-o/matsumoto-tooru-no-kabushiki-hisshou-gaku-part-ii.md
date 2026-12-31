# Matsumoto Tooru no Kabushiki Hisshou Gaku - Part II (J)

Matsumoto Tooru no Kabushiki Hisshou Gaku - Part II (Japan).nes

- MD5: 3370f0ea0a12655b62bde91ae91b7186
- SHA1: 7894978dc582cd0d4cd181ebf854ff700cd4e11c
- SHA256: 9f52d930a5380659a450fe2d0e421069f8b5fc7f2f4c522721e49d9e58e4f58a

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C2E9, RESET $FFDA, IRQ $FFDA.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C57A. Buttons in `$F9`, `$F8`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
