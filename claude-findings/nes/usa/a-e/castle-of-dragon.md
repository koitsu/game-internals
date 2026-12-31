# Castle of Dragon (U)

Castle of Dragon (USA).nes

- MD5: a8260de57a59288424bd02b85a5a0bbd
- SHA1: 1929a62192ab944f8cca7088051531d80a2bc2c2
- SHA256: 28d4b91a730344eba2bc4b964cc3880efd7b2420b4975d2fd06a3d2c3cbcace6

## Secrets

### Test mode

1. On the title screen press **A, A, Left, Left** and do that **8 times** (32 presses). After a wrong button begin again. There is no time limit.
2. TEST MODE appears on the title screen. **Up** and **Down** choose a line. **A** and **B** change a number by 1, **Right** and **Left** by 16.

| Line | What it does |
|---|---|
| WEAPON | 03 gives you the weapons from the start. 80 or more adds something else, probably armour. |
| the line below WEAPON | your energy, 4 to 8 |
| SOUND | **Start** plays the number |
| the last two | **Start** shows the figures and the stages |

3. Choose EXIT and press **Start**, then start the game. Weapon and energy stay as you set them.

Confirmed: tried in the emulator. (Weapon 03 and energy 08 were set and were still there after leaving the menu. A game with them was not played.)

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0F4, RESET $C000, IRQ $C0D8.

Status: **from code; run in MesenCE.**

Buttons: `$06C1` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 $D086 compares the released buttons with the list at $D0CA (80 80 02 02, eight times) and sets `$050C` to $FF; $D015 then calls the menu at $DA60. `$06FC` = weapon flags, `$06FD` = energy. The same code is in [Dragon Unit](../../japan/a-e/dragon-unit.md).

In the ending, holding exactly A + B + Select + Start + Up + Left swaps the two figures ($D9D2, `$06C1` = $FA). Not tried.

Seen in MesenCE (26 December 2026): `$050C` = $FF and TEST MODE appeared.
