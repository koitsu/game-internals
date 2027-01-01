# Megaman IV (U) (PRG1)

Mega Man 4 (USA) (Rev 1).nes

- MD5: c03db5359fe7f6a052916ac1e84576e2
- SHA1: 05d238c2a3154f0a7fda2ea80496a26389ce747d
- SHA256: 1e06f22247921dab39c2350ae1a96cddf74e6e9d25e9d9ddf53686269547bd7f

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

There are no special passwords either. The test buttons on controller 2 of Megaman III are gone.

## Technical details

Mapper 4, 32x16K PRG, CHR RAM. NMI $C000, RESET $FE00, IRQ $C149.

Status: **from code, not yet run.**

Pad routine: $C37D. `$14` / `$15` controllers 1 and 2 new, `$16` / `$17` held.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

Controller 2 is read, but nothing uses it. The test buttons of Megaman III are gone.

### Passwords

A 6x6 grid with 6 dots, checked at bank 28 $B72D. Five squares must be empty, one of eleven squares gives the number of energy tanks and the other five dots stand for
the beaten bosses and items, plus a checksum. No pattern is singled out.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| bank 13 $B251 to $B410 | Start held | skip the story |
| bank 28 $A04D to $BA8B | D-pad, A, B, Select, Start | title, stage select, password |
| bank 30 $807D to $946E | all | play |
| bank 30 $96D7 to $9962 | D-pad, A, Start | weapon menu |

### Reset

No button is read there.

### Colour tool that nothing opens

Entry 4 of the jump table in bank 28 ($A009 `jmp 9A28`) is a tool of the makers for changing the colours, the same as in the [Japanese version](../../japan/p-t/rockman-4-aratanaru-yabou.md). No call of it was found in the ROM.
