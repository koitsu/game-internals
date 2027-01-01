# Final Fantasy I, II (J)

Final Fantasy I, II (Japan).nes

- MD5: 677d31865de0b12128f7368f90d7b872
- SHA1: 87df20f36225b2b55e8931db8392d768049dd666
- SHA256: 3a160fe08c56c73eb4d4c1222b41dba431d0ddb543dc3654d62b8b5293f07838

## Secrets

The cartridge holds both games.

### Final Fantasy I

#### Sliding puzzle on the ship

1. Board the ship and stop it.
2. Hold **A** and press **B 55 times**.
3. A sliding puzzle with 15 tiles appears. The **D-pad** moves the cursor, **A** slides tiles, **B** gives up.
4. Put the tiles in order to win **100 G**.

If you lose count, open and close the menu and begin again.

Confirmed: the puzzle opened in the emulator and the tiles could be moved. The test for the ship was switched off by hand, and the puzzle was not solved.

#### Map of the whole world

1. On the world map hold **B** and press **Select**.
2. **A** or **B** closes the map.

Confirmed: tried in the emulator.

### Final Fantasy II

#### Faster airship

1. Board the airship and press **B 31 times** without opening the menu.
2. Fly on. From now on the airship can fly at double speed.
3. Each press of **B** switches between the normal and the double speed. It is kept when you save.

Confirmed: tried in the emulator. The airship was given by hand there, and saving was not tried. It is the same in the [single cartridge](final-fantasy-ii.md).

#### Map

Hold **B** and press **Select** on the world map. You need the right item for it.

Confirmed: tried in the emulator. The item was given by hand there.

## Technical details

Mapper 1, 32x16K PRG, no CHR ROM. NMI $0100, RESET $FE2E, IRQ $FEBC.

Status: **read in the code; both games were run in MesenCE.**

Pad routine: the controllers are read at bank 6 $AE68, bank 11 $9A11. Buttons in `$20`, `$03`, `$80`, `$10`, `$00`, `$11`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Final Fantasy I: bank 15 $8267-$8297, the same as in the [single cartridge](final-fantasy.md). Final Fantasy II: bank 31 $D47D/$D48F. `$25` counts the presses of B; when (`$25` + 1) and $1F is 0, bit 0 of `$601A` is set. With it, an even or odd count gives the speed 4 or 8. Map: bank 31 $C18D.

Seen in MesenCE (30 December 2026): the branch at bank 15 $8273 was replaced by `nop nop`, so that the puzzle opens on foot; A held and B 55 times opened it. B + Select opened the map. (Final Fantasy I.)

Seen in MesenCE (31 December 2026): Final Fantasy II, `$42` and `$46` = 8 written by hand on the world map. After 31 presses of B `$601A` bit 0 was 1 and the airship flew 18 squares in the time in which it flew 10 before; the next presses gave 10, 18 and so on. After 30 presses it was still 10. B + Select with `$601A` bit 1 set by hand showed the globe; without it another screen, with the members of the party, opened. The single cartridge has the same code at bank 15 $D47D.
