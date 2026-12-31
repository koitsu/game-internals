# Dragon Slayer IV - Drasle Family (J)

Dragon Slayer IV - Drasle Family (Japan).nes

- MD5: 17cba0a4d3c56aa1a4500883980feee0
- SHA1: 0562a93c783ce624e3b41605112a2b5db911c041
- SHA256: 93eb0f901d4b3d66061c0ee9cae97b58e7a664b9ef6383f20acf264c5495e4f9

## Secrets

The American version is [Legacy of the Wizard](../../usa/k-o/legacy-of-the-wizard.md). The first three secrets are the same there. The ending with a controller in the expansion port works only on the Famicom.

### Help mode

Your life is filled up again when you run out of it, up to three times. You need two controllers.

1. On the title screen press all eight buttons, shared over the two controllers: for example the four directions on controller 2, then **A + B + Select + Start** on controller 1. **Start** must come last.
2. In the game use the wings or the suit of armor (the first two items of the inventory) when you have **no magic left**. The three rescues are now ready.
3. When you run out of life, it is filled up again. Press a direction to go on.

Confirmed: tried in the emulator. The magic and the life were set to 0 by hand. (Two opposite directions at once do not work on a normal D-pad; share them between the controllers.)

### More at the picture on the wall

This needs the help mode of step 1 above. In the family's house put the hand on the lower right part of the small picture on the wall.

- **Music:** press **A**. Each press plays the next of 16 pieces.
- **Items, gold and keys:** while the rescues are ready, press **A + B + Left + Right** together, shared over both controllers. You get 16 of each of 14 items, and a lot of gold and keys.

Confirmed: tried in the emulator. Without the help mode the picture does nothing. For the items the rescues were switched on by hand.

### A present in the shop

In the help mode, choose the round crystal in a shop when you do not have enough gold for it. You get one suit of armor instead, and it costs nothing.

Confirmed: tried in the emulator, with the shop opened by hand. Without the help mode you get nothing.

### The ending

With a controller in the expansion port hold **A + Left + Right** on the title screen. The names of the family and the monsters are shown.

Confirmed: tried in the emulator. It needs a controller that can press Left and Right together.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $D1FE, RESET $C000, IRQ $C000.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$20` both controllers, `$21` expansion port. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

| What | Drasle Family (J) | Legacy of the Wizard (U) |
|---|---|---|
| Eight buttons, `$37` = $1A | bank 6 $AEDE | bank 6 $AED0 |
| Item 0 or 1 without magic, `$37` = $FD | $D5A8 | $D5A8 |
| Life filled up, `$37` + 1 | bank 6 $B368 | bank 6 $B35A |
| Music at the picture (needs `$37` not 0) | $E15C | $E152 |
| 16 items (`$60`-`$6D`), `$5A`, `$5B` | $E174 | $E16A |
| Present in the shop (`$61` = 1) | $E490 | $E481 |
| Ending, `$21` = $83 | bank 6 $AEEC | bank 6 $AEDE |

### Emulator notes

- `$37` = $1A. With Start pressed a little before the directions it did not work.
- 30 December 2026: with no magic (`$59` = 0 by hand) and item 0 in the hand (by hand), B gave `$37` = $FD. With the life `$58` = 0 by hand, `$37` went to $FE, $FF and 0, and the life bar was full each time.
- Picture: hand at `$0A` = $5C, `$0F` = $25. Each A raised `$8E` by one; with `$37` = 0 it did not change. With `$37` = $FD by hand and the four buttons, `$60` and `$6D` = 16 and `$5A`, `$5B` = $80.
- Ending: a controller on bit 1 of $4016/$4017 with $83 held brought the CAST page.
- 30 December 2026, the shop: the shop was opened by hand (the jump at $D43F changed in the emulator's memory to $E433) and sold item 13 for 10 gold (`$80` = $0D, `$81` = 10 by hand). Help mode and 5 gold (`$5A`): A gave `$61` = 1, and the gold stayed 5. Without the help mode `$61` stayed 0. With 32 gold the crystal was bought as usual (`$6D` = 1, 22 gold left) and `$61` stayed 0.
