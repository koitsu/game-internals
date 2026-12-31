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
2. Take a step. From now on the airship can fly at double speed.
3. Each press of **B** switches between the normal and the double speed. It is kept when you save.

Not tried yet: this comes from reading the game's code.

#### Map

Hold **B** and press **Select** on the world map. You need the right item for it.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 32x16K PRG, no CHR ROM. NMI $0100, RESET $FE2E, IRQ $FEBC.

Status: **from code; Final Fantasy I was run in MesenCE, Final Fantasy II was not.**

Pad routine: the controllers are read at bank 6 $AE68, bank 11 $9A11. Buttons in `$20`, `$03`, `$80`, `$10`, `$00`, `$11`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Final Fantasy I: bank 15 $8267-$8297, the same as in the [single cartridge](final-fantasy.md). Final Fantasy II: bank 31 $D47D/$D48F. `$25` counts the presses of B; when (`$25` + 1) and $1F is 0, bit 0 of `$601A` is set. With it, an even or odd count gives the speed 4 or 8. Map: bank 31 $C18D.

Seen in MesenCE (30 December 2026): the branch at bank 15 $8273 was replaced by `nop nop`, so that the puzzle opens on foot; A held and B 55 times opened it. B + Select opened the map. (Final Fantasy I.)
