# Tecmo Baseball (U)

Tecmo Baseball (USA).nes

- MD5: 06abd5a7a493a37d830570451749e0ec
- SHA1: 7244853ab5a8c7d1dc4dccf83dc4c812fbb67f2b
- SHA256: bdb4bcfa2c2022f2ef6d339279eebbb5767d380d6f2d2be8454d35299700f865

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C103, RESET $FF00, IRQ $C106.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $C308, which reads each controller until two results are the same. Held buttons in `$45`/`$46`, copied to `$06`/`$07`; new ones in `$02` (controller 1) and `$04` (controller 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The buttons of the pitcher or the batter are copied to `$04B6` at 5:$85D1 (the side that is on turn). 2:$9035 repeats a held direction.

The other uses are the menus (bank 2 $848C to $8634), Start for the pause (bank 7 $C16A) and to end the demo (bank 7 $CA8F), and the throws to a base: a direction together with A or B (bank 5 $8D94 and $A5F7 to $A8DD). Reset clears the memory and looks at no buttons.
