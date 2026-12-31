# Sunsoft Dev Disk Lot - 'E180L05' no. 2 and no. 3 (J) (disk)

Sunsoft Dev Disk Lot - 'E180L05' no. 2 and no. 3 (Japan).fds

- MD5: 735b84f9da0f756a2b8ea95fc0394ff7
- SHA1: 595c6a860df3f596ff14517cc57e02a34ee445cf
- SHA256: db32d94a6fa0ff8ddba7a1916a25dca874ce91b7d7b670f1244a9ae8d57bc204

## Secrets

### The disk talks to another computer

This is a disk from the makers, with a program called TUSIN OS (communication OS). While it runs, it listens on the Famicom's controller ports. A computer connected there can write to the Famicom's memory, read it and send larger blocks of data. This cannot be used with normal controllers.

No button code was found. Not tried; this comes from reading the code.

## Technical details

Status: **read in the code.** Nothing was run.

Pad routine: the controllers are read at file 0 $D14A, file 0 $D1D1. Buttons in `$F5`, `$0587`, `$056C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- File 1 (TUSIN OS) $D1F3, called from the main loops ($C95D and others): if bit 1 of `$4016` is set, a command byte is received ($D14A: four bits at a time from bits 1-4 of `$4017`, with bit 2 of `$4016` as handshake).
- Command 0 ($D234) writes a block to memory, 1 ($D258) sends a block back bit by bit ($D1A1), 2 ($D281) receives blocks until one has length 0.
- File 3 (COPY.PRG) is a copy program.
- The buttons (`$F5`) only choose menu lines ($C48F-$C59A).
