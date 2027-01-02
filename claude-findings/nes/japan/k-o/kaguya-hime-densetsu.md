# Kaguya Hime Densetsu (J)

Kaguya Hime Densetsu (Japan).nes

- MD5: e1b9a8a74b4c85bef1062aaa28140e23
- SHA1: 083ef41cd1660daf3d1a203d6c2a191ba749ac70
- SHA256: 92eaeed907033948bf17a1590242ba089bc941e986046fc9563cb03b7b619e3b

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FF1E, IRQ $51DF.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 15 $C1DE. Held buttons in `$38` (controller 1); `$5F` is a copy. Controller 2 is read into `$3A`, but never used.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All 45 uses of `$38` and the uses of the copy are ordinary: walking and fighting (bank 15 $F008 to $F944, bank 14 $8DF6 to $9EA0), A to confirm, the menus with Up and Down (bank 14 $A093 and $A34C), Start to begin and for the pause (bank 15 $C822, $F4B6), and Select and Start on one page (bank 14 $A824 and $A829). No test wants several buttons. Reset looks at no buttons.
