# Sangokushi - Chuugen no Hasha (J)

Sangokushi - Chuugen no Hasha (Japan).nes

- MD5: b6937cb23d3db29ab0d2817da61b4408
- SHA1: e1ca2cf111b7a86880b056785c07e480d2486aaf
- SHA256: 051d81d5fa74b09a8df0015ec55f38fd74bfdcb9d8a3f17ea3dcaaabab582db2

## Secrets

### Test of the saved games' memory (needs a special plug)

The game contains a test that the makers used on finished cartridges. It starts only if a special plug connects the output of the console with controller port 2 when the game is switched on. A normal controller cannot do it. The test fills the memory of the saved games with a pattern, so **all saved games would be lost**, and shows one colour as the result.

Not tried; this comes from reading the game's code.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $FA7C, RESET $E000, IRQ $FB12.

Status: **read in the code.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E869, bank 7 $F8EF. Buttons in `$41`, `$43`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- $E02A calls $F8E3 at the start. It sends 46 (hex) bits through `$4016` and each must come back inverted in bit 0 of `$4017`.
- $F900: writes 40 to `$F800`, then checks whether $6000-$7FFF holds the pattern of $F96B. If not, it writes the pattern and checks again. The whole palette becomes 01 (the pattern was already there), 37 (it was written now and is correct) or 16 (it is wrong), and the game stops.
- The other uses of the buttons are menus. The place that the filter pointed out (bank 2 $A458) packs a map position.
