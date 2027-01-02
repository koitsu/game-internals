# Moero!! Junior Basket - Two on Two (J)

Moero!! Junior Basket - Two on Two (Japan).nes

- MD5: 199614724452ac0365374a4908293003
- SHA1: daa1799a41bb3e31a9c8dbd1e37095cd3ae3fe68
- SHA256: 595c2b932e1bf7945d2052314db7d3babf0ef868e16d65c1163d1176b363a37d

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 75, 8x16K PRG, 16x8K CHR. NMI $E13C, RESET $FFD0, IRQ $E17D.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $E18A, which also reads controllers in the expansion port. Held buttons in `$06` and `$07`, new ones in `$08` and `$09`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The uses are ordinary: the menus (a held button repeats, bank 6 $9268), Start for the pause (bank 7 $E0B6) and to leave the demo, and the play.
