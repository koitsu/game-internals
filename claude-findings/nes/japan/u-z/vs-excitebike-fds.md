# Vs. Excitebike (J) (disk)

Vs. Excitebike (Japan) (En).fds

- MD5: d02c0c755b32bf953b4151cfd2744e54
- SHA1: 2cd02811be6a3ef51c0c3c2a07e0049772178ef3
- SHA256: 2d6c8ee3768ccf70b572c99fefa3f3583d1025337da2c87b8df823a33ed6df3a

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at file 0 $67DE. Buttons in `$1E`, `$70`, `$1C`, `$F5`, `$31`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

File 8 $960E compares the position of a rider with a list of four places. $9C28 is an ordinary test of A and B on the track.
