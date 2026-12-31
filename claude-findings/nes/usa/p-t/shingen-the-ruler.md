# Shingen the Ruler (U)

Shingen the Ruler (USA).nes

- MD5: adae27f995e6e6d35a6ac56580619c88
- SHA1: 4dafe6b6d5f2972d7fba51c649bbfe7f3817f432
- SHA256: 132ea129c2f58b3812725b0b91353a7d9df4867270e4c6614eb124bd074f9da0

## Secrets

### Give a province the highest values

1. In the army command choose the first entry (more soldiers) and enter a number.
2. When the game asks whether you are sure, hold exactly **A + Down** on **controller 2** and answer **NO**. A jingle plays.
3. Let go of controller 2 and hold exactly **B + Start + Up** on controller 1.
4. Enter the number of a province. By the code its values become 100 or more, some of them 9999, and its lord's values become 100.

Not tried yet: this comes from reading the game's code.

### Set a mine to 100

In the command for the mine enter **0** as the amount and confirm with **YES** while you hold exactly **B + Down + Left** on **controller 2**. By the code the mine's value becomes 100.

Not tried yet: this comes from reading the game's code.

### Clear two marks of a province

At the question whether to save, answer **NO** while you hold exactly **A + Up + Right** on **controller 2**. Two marks of the province are cleared; perhaps it may act again in this turn.

Not tried yet: this comes from reading the game's code.

### Sound test

1. Switch on or press **Reset** and keep holding **A + B** on controller 1 and any button on controller 2 until the title picture comes.
2. When the title picture comes, hold exactly **A + B + Right** on **controller 2** and press **Start** on controller 1.
3. By the code two numbers appear: **Start / Select** change them, **A / B** play.

Not confirmed: in our tries the normal title menu appeared.

### Another picture after the ending

On what is probably the last picture of the ending hold exactly **A + B + Select + Start** on controller 1 and exactly **A + B** on controller 2. By the code another picture is shown.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $FEF8, RESET $FFD9, IRQ $FEA0.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$0200`/`$0201` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Where the codes are

Bank 14 unless noted, `$0200` controller 1 and `$0201` controller 2, always compared exactly.

- Province: $9B8A `cmp #$21`, then bank 7 $9609 `cmp #$1A`; values from $968A.
- Mine: $B229 `cmp #$62`, province byte $0C = 100.
- Marks: $B6E6 `cmp #$91`, bits 1 and 7 of province byte $34.
- Debug view: $811B, controller 2 exactly A + Left at the start of a turn (`cmp #$41`) while controller 1 holds Select or Right with A or B; stored in `$603F`. In the American version it shows a table of all provinces and takes 50 for a random number.
- Sound test: bank 12 $9808 (controller 1 exactly A + B) sets `$0520` = 0, then $9883 `cmp #$83`, $95A2.

Seen in MesenCE (2026-12-26): `$0520` = 0 and `$0201` = $83 when Start was pressed, but the title menu came as usual.

Picture: bank 12 $ABEA `cmp #$0F`, `cmp #$03`.

The Japanese version is [Takeda Shingen 2](../../japan/p-t/takeda-shingen-2.md).
