# Final Fantasy (J)

Final Fantasy (Japan) (Rev 1).nes

- MD5: 1ed274535b951542b908d0e05743122f
- SHA1: 0d13585f643f436c9a4193350395746b308032f2
- SHA256: 3991995d99ada6bd2f9a9c9abf522d1d890c5f1df55b051c90f1e71e2fd5b5af

Final Fantasy (Japan).nes

- MD5: 81741b7847fa2afda6118df1ebc0bfc6
- SHA1: d32d1a93902115ff8261496c943caebff0ef046b
- SHA256: e65972d957da55514419e2e54a1edb14c9ed680ffa56bd0d5d34e40940e0b2bf

## Secrets

### Sliding puzzle on the ship

1. Board the ship and stop it.
2. Hold **A** and press **B 55 times**.
3. A sliding puzzle with 15 tiles appears. The **D-pad** moves the cursor, **A** slides tiles, **B** gives up.
4. Put the tiles in order to win **100 G**.

If you lose count, open and close the menu and begin again.

Confirmed: the puzzle opened in the emulator and the tiles could be moved. The test for the ship was switched off by hand, and the puzzle was not solved.

### Map of the whole world

1. On the world map hold **B** and press **Select**.
2. **A** or **B** closes the map.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $FECF, RESET $FE2E, IRQ $FEEE.

Status: **from code, compared with the American version; run in MesenCE.**

Pad routine: the controllers are read at bank 11 $9A11, bank 12 $97D5. Buttons in `$20`, `$11`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 15 $C267: `$25` (B presses) = $37 (55), `$42` = 4 (ship), A and B held; the puzzle is at bank 13 $AE10, the prize at $C8A6. Bank 15 $C1A6: Select with B held shows the map. See the [American version](../../usa/f-j/final-fantasy.md).

Seen in MesenCE (30 December 2026): the branch $C273 was replaced by `nop nop`, so that the puzzle opens on foot; A held and B 55 times opened it. B + Select opened the map.
