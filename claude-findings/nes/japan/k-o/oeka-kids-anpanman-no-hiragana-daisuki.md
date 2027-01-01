# Oeka Kids - Anpanman no Hiragana Daisuki (J)

Oeka Kids - Anpanman no Hiragana Daisuki (Japan).nes

- MD5: a3bce9f8bec7acc54f065ef7df2b66d0
- SHA1: debefc777d49f099e3ccc7b6191ae665d1217abe
- SHA256: e8e5e63f592b7b59eda7d4bfe322a3a9860a3be97a0dfbcfeba728221fe69e21

## Secrets

None found. The tests of the drawing tablet were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 96, 8x16K PRG, no CHR ROM. NMI $FFC8, RESET $F208, IRQ $FFC8.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 1 $B382, bank 1 $B3F4. Buttons in `$2A`, `$2C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bit 2 of $4017 (bank 1 $B40B) is not a button: the program waits for the drawing tablet there.

The game does not use the controllers. Its only inputs are the place of the pen and whether it touches the tablet (the button variable is only 0 or 1). The places that the program compares with fixed numbers (`$40` with $EF and $F8) are the edge of the tablet.
