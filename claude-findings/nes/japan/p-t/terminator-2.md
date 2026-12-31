# Terminator 2 (J)

Terminator 2 (Japan).nes

- MD5: fff466af71e5c592066dfb43f94659bf
- SHA1: 10dafcce1c6fa760addde233c4ff51b205d000b7
- SHA256: d551c7134546b7818b61a4a567c823bff726f9d9c1ae87d4125473edf523e01e

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C0C0, RESET $FDF1, IRQ $C1FB.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

The controllers are read at bank 7 `$D49B`: one byte for each button, `$7F`-`$86` = Right, Left, Down, Up, Start, Select, B, A. Bit 7 = pressed now, bit 6 = pressed one picture before.

The American version was read too and has no secret either (`usa/p-t/terminator-2-judgment-day.md`).
