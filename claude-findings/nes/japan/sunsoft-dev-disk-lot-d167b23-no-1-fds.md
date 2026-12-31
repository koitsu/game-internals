# Sunsoft Dev Disk Lot - 'D167B23' no. 1 (J) (disk)

Sunsoft Dev Disk Lot - 'D167B23' no. 1 (Japan).fds

- MD5: ebb671e971b187200bd4f0860e56de43
- SHA1: ef31b6426ffa2222c3108cf50b6c63d3f56dbb09
- SHA256: 1ec9faac5b7ecb52a5de0b18925b3d022bb5b902504e3c8178ab9281c930d756

## Secrets

This is a disk that the developers used while they made a game. The program has two functions for testing. Both come from reading the code only.

### Hold the picture

Hold **Start**. The game waits, and a number shows. **Up / Down** moves the picture, **Left / Right** changes the number.

### Stop the program

While you do that, also hold **Select**. The program stops for ever; only Reset helps.

## Technical details

Status: **read in the code.** In MesenCE only the start of the disk was seen; it ended with DISK TROUBLE ERR.24.

Buttons: `$F7` held, `$F5` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- File 1 $C8EA: while Start is held (`$F7`) the game stays in a loop. Up and Down change the scroll value `$FC` ($C981, $C96E), Left and Right change `$5F` by $10.
- The loop calls $B743. With Start + Select held it ends at `jmp $B75E` at $B75E, an endless loop.
- The disks no. 1, 3, 4, 5 and 6 have these bytes at the same places. No. 2 does not have them.
