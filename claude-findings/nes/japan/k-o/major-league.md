# Major League (J)

Major League (Japan).nes

- MD5: 302fe86f91678dcd76292b9d4c5238c5
- SHA1: 940ac20c70c597ba3aba9151b114fe10d612ae4c
- SHA256: ffe905a65cc8d128518722524caf79cd76ab58b07cdb266f366db7d46ac985dc

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 32, 8x16K PRG, 16x8K CHR. NMI $FD97, RESET $FD3E, IRQ $FD3E.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 7 $FEBB. Buttons in `$0A`, `$0B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All comparisons are with positions of the players on the field and with numbers of players. 7:$FE22 is the mark in the RAM that survives a reset.

$A371: $12, $22 and $42 (B with one direction) are orders during play. No place wants more than that.
