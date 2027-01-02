# Kujaku Ou (J)

Kujaku Ou (Japan).nes

- MD5: 8ff50ea37da5c0de89cafaaeea63b327
- SHA1: b3bb0dd1bf15662f42eab636d3e1e1b9956c5fa3
- SHA256: cb9a75cae2dc1196257006dc56d52ada1861e754e25e0da4be27123f45827b29

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $FF00, IRQ $FF00.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 15 $D158. New buttons in `$F9`, held ones in `$F7` (controller 1). Controller 2 is read into `$FA` and `$F8`, but never used.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Every use is ordinary: the menus (bank 15 $D29A to $D2D4 and $CBEA), the directions with A or B ($E187 to $E1AB), A or B to go on ($C96C, $D545, $E227), Start to skip the opening (bank 14 $AE92 to $AEF4), and the letters of the password (bank 14 $BA13).

The password has 20 letters in `$0780` to `$0793`. Bank 15 $E6B5 turns each into 5 bits, and $C2D5 compares a check number. No list of special words was seen there. Reset looks at no buttons.
