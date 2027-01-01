# Ys III - Wanderers from Ys (J)

Ys III - Wanderers from Ys (Japan).nes

- MD5: 7ee5310ca895d32ada2a363b47ab4614
- SHA1: 69e1c672afdff85411f8b1e774a0947c542dd384
- SHA256: 6ed1249941c66bfc545db92bac543aa063d659c55ff2a15c92fe6b8d63e3e61c

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 118, 16x16K PRG, 16x8K CHR. NMI $C110, RESET $E100, IRQ $F9A0.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The names and passwords, if the game has any, were not read for special words. Nothing was run.

Pad routine: the controllers are read at bank 15 $C2A7. Buttons in `$0261`, `$025F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The 16 numbers at bank 15 $F4E3 are the mark of the save RAM.

The pad routine ($C264) gives the new buttons to `$7A` and the held ones to `$73`. Their uses are walking, jumping, the sword, the menus and the pause. Controller 2 is read into `$025C`, which nothing uses.
