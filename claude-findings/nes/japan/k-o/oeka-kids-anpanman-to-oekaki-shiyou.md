# Oeka Kids - Anpanman to Oekaki Shiyou!! (J)

Oeka Kids - Anpanman to Oekaki Shiyou!! (Japan).nes

- MD5: ae2ed463ec61d8e6bd595bd277379116
- SHA1: e9a433da66690dcd9ee60107bf73012e5de65580
- SHA256: cd19662aed67d1e3cb75aa20bdd3f3749fafb4fc55c19283ce07d741dbf99e58

## Secrets

None found. The tests of the drawing tablet were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 96, 8x16K PRG, no CHR ROM. NMI $FF0A, RESET $F008, IRQ $FF0A.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 1 $B19E, bank 1 $B217. Buttons in `$22`, `$24`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bit 2 of $4017 (bank 1 $B22E) is not a button: the program waits for the drawing tablet there.

The game does not use the controllers. Its only inputs are the place of the pen and whether it touches the tablet (the button variable is only 0 or 1). The places that the program compares with fixed numbers (`$37` with $EF and $F8) are the edge of the tablet.
