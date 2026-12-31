# Magic John (J)

Magic John (Japan).nes

- MD5: ed254c574dc76e00570fe6b70debe6aa
- SHA1: 8b2b3cacdf147496f4830f40860d62efb0f00e82
- SHA256: 9016edf86ec64c49a4244ef1d223d743e0ab0d74757a2b9ad72755534d1ff9b6

## Secrets

### Stage select and sound test

1. On the title screen press **Up, Down, Down, Left, Left, Right, Right** on controller 1. These must be the last seven buttons before step 2.
2. Press **Start**. A hidden menu opens with ROUND, DEMO, MUSIC and EFFECT.
3. **Select** goes through the lines, **Up** and **Down** change the value, **A** confirms.

Confirmed: tried in the emulator.

### Names of the makers

1. On the title screen press **Left, Left, Right, Up, Down, Down, Up** on **controller 2**.
2. Press **Start** on controller 1. The names of the people who made the game are shown in big letters.

Confirmed: tried in the emulator.

The American version, [Totally Rad](../../usa/p-t/totally-rad.md), has the same codes.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $E0C2, RESET $E000, IRQ $E1A6.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $E463. new `$FA`/`$FB`, held `$FC`/`$FD`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: stage select and sound test

On the menu screen press **Up, Down, Down, Left, Left, Right, Right** on controller 1 as the last seven presses, then **Start** on the last line of the menu (`$0344` = 4).
(bank 0 $B188, table $B19B.) A hidden screen opens ($AF13). **Select** goes through its lines, **Up/Down** change the value and **A** confirms. The first line is the
stage: 17 entries from "ROUND 1-1" on ($B279).

Seen in MesenCE (26 December 2026): both codes belong to the title screen (after the opening, which Start skips). The first one opened ROUND 1-1, DEMO 1, MUSIC 01 and EFFECT 01, the second one the word STAFF in big letters: the names of the makers.

### Secret 2: another hidden scene

On the same menu press **Left, Left, Right, Up, Down, Down, Up** on **controller 2**, then **Start** on controller 1 on the last line ($B1BD, table $B1D0). The game jumps to a scene of its own ($B804).
From code only I cannot say what it shows.
