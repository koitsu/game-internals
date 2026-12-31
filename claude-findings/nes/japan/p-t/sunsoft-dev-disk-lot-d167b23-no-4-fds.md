# Sunsoft Dev Disk Lot - 'D167B23' no. 4 (J) (disk)

Sunsoft Dev Disk Lot - 'D167B23' no. 4 (Japan).fds

- MD5: 057c550ab6b399f3150b2678b4465c6f
- SHA1: 74ac71afee7365fcdd4f14dd9839f4b1495794ee
- SHA256: fc0f77e81df0c0ffcb9c78032dc0365bc7033ffe977e028935fe2bbab78196c0

## Secrets

This is a disk that the developers used while they made a game. The program has two functions for testing. Both come from reading the code only.

### Hold the picture

Hold **Start**. The game waits, and a number shows. **Up / Down** moves the picture, **Left / Right** changes the number.

### Stop the program

While you do that, also hold **Select**. The program stops for ever; only Reset helps.

## Technical details

Status: **read in the code.** Nothing was run.

Buttons: `$F7` held, `$F5` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- File 1 $C8EA: while Start is held (`$F7`) the game stays in a loop. Up and Down change the scroll value `$FC` ($C981, $C96E), Left and Right change `$5F` by $10.
- The loop calls $B743. With Start + Select held it ends at `jmp $B75E` at $B75E, an endless loop.
- The disks no. 1, 3, 4, 5 and 6 have these bytes at the same places. No. 2 does not have them.
