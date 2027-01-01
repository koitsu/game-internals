# SD Gundam Gaiden - Knight Gundam Monogatari 3 - Densetsu no Kishi Dan (J)

SD Gundam Gaiden - Knight Gundam Monogatari 3 - Densetsu no Kishi Dan (Japan).nes

- MD5: 4a9d89831f4db1513b25f4651efa3ee1
- SHA1: a8877f63d9d6bc01b244d0afe61ef028da3ef36e
- SHA256: fa793f1153719a8950a3be187f9a6fad7ccaa2c59ee923d08d93c50b3fb221d7

## Secrets

None found. The button tests of the whole game were read in the code.

Test functions of the makers are still inside, for example one that changes the number of the map and one that lets you walk through obstacles. A fixed value in the cartridge switches them off, and no button switches them on.

## Technical details

Mapper 16, 16x16K PRG, 32x8K CHR. NMI $CD56, RESET $C628, IRQ $CF97.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. The only run in MesenCE is noted below.

Pad routine: the controllers are read at bank 15 $CAFF. Buttons in `$22`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

SDG3 (bank 8 $AA64) is the mark of the save RAM.

### The makers' switch

The byte at $FFF9 (last bank) is $FF. 14 places read it, and $80 or more means that the test function is skipped:

- bank 8 $AA39: Start held: the saved game is ignored.
- bank 14 $A926: with `$FE` = 2, A and B ($A9A4) change `$BF`, the number of the map, from 0 to $94, and Start goes on. An earlier version of this page called this a sound test; that was wrong.
- bank 14 $AA73 and $AB6F: B held: the test whether you can walk there is skipped.
- bank 14 $B580 and $ACCD (B on controller 2), bank 13 $B79D and bank 15 $CDF4 (A on controller 2): not worked out.
- bank 5 $BA9B, bank 11 $A859, $B144, $B378, bank 12 $B7E2, bank 13 $B891, bank 14 $AFE6: depend on `$FE`, `$FF` or other fixed bytes.

The [second game](sd-gundam-gaiden-knight-gundam-monogatari-2-hikari-no-knight.md) reads the same byte at 11 places, and it is $FF there too. The first game does not read it.

Seen in MesenCE (31 December 2026): with $FFF9 changed to 0 in the memory of the emulator the title and a new game start as usual. The functions themselves were not tried.
