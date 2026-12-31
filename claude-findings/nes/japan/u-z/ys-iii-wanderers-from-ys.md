# Ys III - Wanderers from Ys (J)

Ys III - Wanderers from Ys (Japan).nes

- MD5: 7ee5310ca895d32ada2a363b47ab4614
- SHA1: 69e1c672afdff85411f8b1e774a0947c542dd384
- SHA256: 6ed1249941c66bfc545db92bac543aa063d659c55ff2a15c92fe6b8d63e3e61c

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 118, 16x16K PRG, 16x8K CHR. NMI $C110, RESET $E100, IRQ $F9A0.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C2A7. Buttons in `$0261`, `$025F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The 16 numbers at bank 15 $F4E3 are the mark of the save RAM.
