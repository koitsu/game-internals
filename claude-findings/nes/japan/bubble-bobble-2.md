# Bubble Bobble 2 (J)

Bubble Bobble 2 (Japan).nes

- MD5: fcc74d4fe6c5057070c54048547b5c64
- SHA1: f8e005f022f6369990febab2d951bd957437c3e2
- SHA256: f19ef05e74e31b62c70e73d5806d7e3563d4732fedcec6365f796a40b080ac5f

## Secrets

### Two codes in the ball games

In a bonus stage with a ball game press **Start** to pause and hold **Up**.

- Press **A**: a friend plays the other side.
- Press **B**: many balls. This works only in the bonus stage after round 60.

The same buttons again switch it off. The [American version](../usa/bubble-bobble-part-2.md) has the same codes.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 48, 8x16K PRG, 16x8K CHR. NMI $E14F, RESET $E000, IRQ $E139.

Status: **from code.** Nothing was run.

Buttons: `$0A` held, `$0E` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 3 $BB60: Up in `$0A`, then A toggles `$A4` and B toggles `$AA` (B only with `$8F` = 3).

Leftover: a round select on controller 2 (bank 4 $9CF6) with no caller.
