# Meimon! Daisan Yakyuubu (J)

Meimon! Daisan Yakyuubu (Japan).nes

- MD5: 7b80643b9d08de4f924c21aabefc5860
- SHA1: fc1c79436db5dc28436821057dbb2bf6fffa61cb
- SHA256: f9bea8b10ad022ea1160359954a3736774bc3f063e19f7aec5ba7eadf97de632

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 16, 8x16K PRG, 16x8K CHR. NMI $FB15, RESET $F9E2, IRQ $FE65.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 7 $C29A. Buttons in `$0415`, `$1B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

`$0415` is copied to `$0419` for the side that is on turn. $D020 (A or B in the field) and the menus are ordinary.

$92C4 and $B5B2 only look for Start. $BE80 repeats a button that is held.
