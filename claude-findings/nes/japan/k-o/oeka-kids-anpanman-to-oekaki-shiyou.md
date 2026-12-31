# Oeka Kids - Anpanman to Oekaki Shiyou!! (J)

Oeka Kids - Anpanman to Oekaki Shiyou!! (Japan).nes

- MD5: ae2ed463ec61d8e6bd595bd277379116
- SHA1: e9a433da66690dcd9ee60107bf73012e5de65580
- SHA256: cd19662aed67d1e3cb75aa20bdd3f3749fafb4fc55c19283ce07d741dbf99e58

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 96, 8x16K PRG, no CHR ROM. NMI $FF0A, RESET $F008, IRQ $FF0A.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 1 $B19E, bank 1 $B217. Buttons in `$22`, `$24`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bit 2 of $4017 (bank 1 $B22E) is not a button: the program waits for the drawing tablet there.
