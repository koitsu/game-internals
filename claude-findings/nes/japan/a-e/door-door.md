# Door Door (J)

Door Door (Japan).nes

- MD5: 95aad89a763afe83b6128b6f46431c28
- SHA1: d45149b8d2e9a1d65687e614550355546cc3efc9
- SHA256: 8f58cc8735562462e3298093d042d14892fcdd4b2c54046da940297f03c91c5d

## Secrets

### Jump to round 25

1. In the first round of a game (R-00) wait for the second, bad item. It comes to the same place as the good one before it, a striped sweet to the left of where you start, later in the round.
2. Hold **A** and **B** (you jump), land, and walk onto the item while you still hold both.

You are hit, but you lose no life, and the game goes on in round 25.

Confirmed in the emulator, with the clock of the items moved forward and the player put on the item by hand. With only A held you lose a life and stay in the first round.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C000, RESET $C3B5, IRQ $EF25.

Status: **from code; the jump was run in MesenCE with help.**

Buttons: `$E7` held, `$E6` previous. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

$DC50 (only with the round `$F3` = 0): `lda $E7; and #$03; cmp #$03` stores $19 in `$F3` and gives the life back. The item is at `$B7`/`$B8`; its timer `$B9`/`$BA` shows the bad one from $01B8 to $01FF ($DBAE). In the demo `$F3` is 1.

Seen in MesenCE (30 December 2026): `$B9` = $99 by hand made the good item appear at `$B7`/`$B8` = $05CF. Then `$BA` = 1 and `$B9` = $B5 by hand, and the player (`$05`/`$06`) kept on the item. With A + B: `$F3` = $19, R-25 on the screen and still 3 lives. With A alone: `$F3` = 0 and 2 lives.
