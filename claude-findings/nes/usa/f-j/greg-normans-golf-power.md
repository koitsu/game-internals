# Greg Norman's Golf Power (U)

Greg Norman's Golf Power (USA).nes

- MD5: 0f91e47931c87d105d0dd06bac27c699
- SHA1: c50aa808d7c2df517df60a57e7c2f06bf3f0fb03
- SHA256: b9aa72fd5526ff6a0b7b57c5782eaa8143e2163e08bae5e1fd3afb4f386e6861

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $E155, RESET $FFF3, IRQ $E398.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 4 $9B98, bank 6 $8B20. Buttons in `$11`, `$95`, `$97`, `$07BF`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The odd comparisons are ordinary work of the game. Bank 6 $97CA compares a name with the saved names, not with a fixed word.
