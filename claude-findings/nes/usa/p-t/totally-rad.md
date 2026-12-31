# Totally Rad (U)

Totally Rad (USA).nes

- MD5: 7fd4958accb282676c9f125c1ab1ee69
- SHA1: 029fa80d95443b028acfb86087740ec5749aa129
- SHA256: bb96a44f083a7fef6feca5c528b51c43b9033865b1b3da35ca8c83fa5221b0b1

## Secrets

### Stage select and sound test

1. On the title screen (PUSH START BUTTON) press **Up, Down, Down, Left, Left, Right, Right** on controller 1. These must be the last seven buttons before step 2.
2. Press **Start**. A hidden menu opens with ROUND, DEMO, MUSIC and EFFECT.
3. **Select** goes through the lines, **Up** and **Down** change the value, **A** confirms.

Confirmed: tried in the emulator.

### Names of the makers

1. On the title screen press **Left, Left, Right, Up, Down, Down, Up** on **controller 2**.
2. Press **Start** on controller 1.
3. The names of the people who made the game are shown in big letters, with pictures. They go round and round. Press Reset to leave.

Confirmed: tried in the emulator.

The Japanese version, [Magic John](../../japan/k-o/magic-john.md), has the same codes.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E0BF, RESET $E000, IRQ $E19A.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $E3DF. new `$FA`/`$FB`, held `$FC`/`$FD`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The Japanese version is [Magic John](../../japan/k-o/magic-john.md). Both codes are the same there.

### Secret 1: stage select and sound test

On the menu screen press **Up, Down, Down, Left, Left, Right, Right** on controller 1 as the last seven presses, then **Start** on the last line of the menu
(bank 0 $B1B0, table $B1C3). A hidden screen opens ($AF11). **Select** goes through its lines, **Up/Down** change the value and **A** confirms.

### Secret 2: another hidden scene

On the same menu press **Left, Left, Right, Up, Down, Down, Up** on **controller 2**, then **Start** on controller 1 on the last line (table $B1F8). The game jumps to a scene of its own.
From code only I cannot say what it shows.

### What the second code shows

Correction: it is known now. The code (bank 0 $AF0C) starts state $1C, bank 0 $B85B. It shows 13 pages of text (table $B943): STAFF, MAIN PROGRAM and so on, in big letters. The picture goes by the lowest three bits of `$D9`. The pages repeat for ever. This code is the only way to the scene.

To test: watch `$DC` = $1C.

Seen in MesenCE (26 December 2026): both codes belong to the title screen with PUSH START BUTTON. The first one opened ROUND 1-1, DEMO 1, MUSIC 01 and EFFECT 01 (`$0363` = $80), the second one the word STAFF in big letters below the title. The names were not waited for.
