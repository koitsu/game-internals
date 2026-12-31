# Tsuppari Oozumou (J)

Tsuppari Oozumou (Japan).nes

- MD5: 8203754c9e1844deca3445003784e5ab
- SHA1: 185bc5fb11c65db3d1f5d4c9cce5b0388cb4bd92
- SHA256: 98ed9d4dc17b33d9d3d193ae632dceadce811f1d0112950663271da13f124e57

## Secrets

### A special move

There is a hidden throw. The game remembers your last five moves; when they are, in this order, the moves number **2, 2, 2, 0, 4**, the next attack becomes a special one (number 7).

Not tried yet: this comes from reading the game's code. Which buttons belong to these numbers was not found out.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8050, RESET $8000, IRQ $8050.

Status: **read in the code.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80F2. Buttons in `$0304`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- `$0345` is the number of the move. Bank 0 $8620 keeps the last five of each wrestler at `$052C`, and how many there are at `$052B`.
- $98F6: when there are five and they are the same as 02 02 02 00 04 ($9C87), `$0344` = 7, the other wrestler gets `$76` = 3F and the usual check of the attack is skipped.
- A second list, 00 00 00 05 ($9C8C), is compared with the last four moves at $98C2.
