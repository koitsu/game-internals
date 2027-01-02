# Lutter (J) (disk)

Lutter (Japan) (Disk Writer).fds

- MD5: 3288b749c656d1dc309330ab06df2d05
- SHA1: 26be501588915378dc560add6cdcd168cc2dab12
- SHA256: 748334aa04ed1b6512630f28a8449446e8a42e389c5a8ee2e3dc1d65059e696c

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: file 0 $D9C0 for the title (both controllers together in `$33`) and file 16 $93EB for the game (both together in `$0689`). The game calls $93E1, which gives the held buttons.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All 28 calls of $93E1 and the one test of `$33` were read. They are ordinary: Start on the title (file 0 $D34D), waiting for a button or until all are let go (file 16 $9383 to $93C0), walking, a door that wants one direction ($6B0B), the menus and A or B to go on. Controller 2 does the same as controller 1. The start of the program was not searched for more than this.
