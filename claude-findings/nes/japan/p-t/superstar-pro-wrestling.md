# Superstar Pro Wrestling (J)

Superstar Pro Wrestling (Japan).nes

- MD5: ac543e46aa5447788c7aafe949fc3cd9
- SHA1: 41f1ae544164f93a0323925df68ee8242ef7f958
- SHA256: 6ab76e77c1e9fc80a28e37f3e586126c496fc841f644e8dc3a30214855ce1ea3

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $D312, RESET $FFD8, IRQ $D3F6.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

The controllers are read at bank 7 `$DDB8`: `$F5`, `$F6` new (controllers 1 and 2), `$F1`, `$F2` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

- Bank 7 $C1B4, $C217 and $C232: the title, Start and Select.
- Bank 1 $80A0 to $80D5: the direction for all menus; Select works like Down.
- Bank 1 $819E, $81D0, $8203 and bank 7 $C5F8, $C8F5: held Start leaves the pictures before a fight.
- Bank 3 $A464 to $AF00 and bank 7 $E1AF to $F52A: the moves. Some need A + B together ($A3CD) or both with Left or Right ($ABB9); these are normal moves.
- Bank 3 $B1B4 and $B1D6: A or B at the edge of the ring, for each player.
