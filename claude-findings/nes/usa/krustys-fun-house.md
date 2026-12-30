# Krusty's Fun House (U)

Krusty's Fun House (USA).nes

- MD5: 0fcfe5d87068541182c996e52da45802
- SHA1: cb8926a1dbab3a773ce23469119ebe176da2b4a6
- SHA256: 8ab14fdc8988c6c031e4a685317fb4c9e45b247767de440ac03d534b0672ce4b

## Secrets

### Cheat password

1. On the password screen enter **FLAVE** and leave the last three places empty.
2. By the code your items are filled up, and during play you can finish or leave a level: hold **B** and press **Select**.

Not tried yet: this comes from reading the game's code.

### Have the password filled in for you

Hold exactly **B + Select + Up** on controller 1 and exactly **Start** on controller 2 while you press **Reset**. By the code FLAVE is then already on the password screen.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $E2CD, RESET $F995, IRQ $E2A0.

Status: **from code.** Nothing was run.

Buttons: `$0B`/`$0C` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Password FLAVE

$8367-$8381 compares `$0694` with the table at $93C7; entry 5 is FLAVE: `$031C` eor #$80, `$0331` = 4. `$051D`-`$0522` are filled at $C3FB; B + Select at $86FD. More uses at $9083, $C0C5 and $DFBE were not fully understood. The word GLPLONKA is in the table too, but the search never gets there.

Reset: last bank $FA5B `lda $0B; cmp #$68`, `lda $0C; cmp #$10`. B at Reset clears the memory.

Leftover: B on controller 2 for no damage ($E3AE), without a caller.

In MesenCE (2026-12-26) the game started normally after the Reset code; the password screen was not reached, so nothing was confirmed.
