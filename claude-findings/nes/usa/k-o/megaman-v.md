# Megaman V (U)

Mega Man 5 (USA).nes

- MD5: efc39ebe851e946f8258a45f8a08c44f
- SHA1: cfe3b9a0d70f36e5d77c2df353432c6042929b1e
- SHA256: 010673ff28a6e9e29857260a5acaaff20b44dd09487a48900f6ab71fbcc66d13

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

Test buttons of the developers on controller 2 (freezing the game, walking through walls, no damage) are still in the game, but they are switched off.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $C000, RESET $FE00, IRQ $C169.

Status: **from code, not yet run.**

Pad routine: $C2E5. `$14` / `$15` controllers 1 and 2 new, `$16` / `$17` held.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no working secret codes found

The game still contains a set of test buttons for controller 2, but they were switched off.

### Leftover: test buttons on controller 2

The last thing the pad routine does ($C33C) is set both controller 2 values to 0. Everything below is still in the ROM and can never be triggered:

| Controller 2 | Effect | Code |
|---|---|---|
| Left | freeze and unfreeze the game | $DE73 |
| Right | open a palette editor; Select on controller 1 leaves it | $DF2A, $E4A6 |
| hold Up | walk through walls and floors | $C4A4, $C5AD |
| hold B | no damage from touching enemies, no death in pits | bank 14 $82A5, $82C8, $E01F |
| Down, A | flip Megaman upside down; go to the next stage. In a test loop that nothing jumps to | $E43E |

Replacing the four bytes at $C33E to $C341 (`sta $15`, `sta $17`) with `nop` ($EA) would bring back all but the last row.

### Passwords

A 6x6 grid with 3 red and 3 blue dots, checked at bank 11 $A6AB. No pattern is singled out.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| bank 6 $81DE | Start held | skip the story |
| bank 11 $A0A6 to $A7AB | D-pad, A, B, Select, Start | title, stage select, password |
| bank 0 $A0A3 to $A111 | D-pad, A, Start | weapon menu |
| bank 13 $A092 to $B554 | all | play |

### Reset

No button is read there.
