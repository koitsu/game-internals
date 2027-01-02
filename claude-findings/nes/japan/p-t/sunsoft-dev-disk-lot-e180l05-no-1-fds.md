# Sunsoft Dev Disk Lot - 'E180L05' no. 1 (J) (disk)

Sunsoft Dev Disk Lot - 'E180L05' no. 1 (Japan).fds

- MD5: 8b9b56fd93cfd97f832773fe4950cd6f
- SHA1: e655499d48f6959b01943cb57d75ee4f92f4d9dd
- SHA256: feed979a13af97d64e6b760463a6b55e4efb4359b7dff58cf79fda15fc2eb68b

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Status: **read in the code; no secret found;** the program does not use the controllers at all. Nothing was run.

Pad routine: none.

This disk of the makers holds a program that copies disks (COPY.PRG). It has no read of `$4016` or `$4017`, calls none of the routines of the BIOS for the controllers and never uses `$F5` to `$F8`. It looks only at the disk drive (`$4032`, file 1 $6457 to $64E2), so it goes on when you change the disk.
