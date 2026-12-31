# Kyuukyoku Harikiri Stadium - Heisei Gannen Ban (J)

Kyuukyoku Harikiri Stadium - Heisei Gannen Ban (Japan).nes

- MD5: 5a3d8fbc873ae98349994fb9bc4320dd
- SHA1: 23253798fc3fafea82017c915b89cb4be28dbc6d
- SHA256: 48a79201cd544345a0582d5d2745b515b52c12737ee866498ddad2161048e571

## Secrets

### Extra points for your own team

This needs a game in which all 14 opponents have been beaten.

1. In the 9th inning with two outs open the pause menu.
2. Hold **A + B + Up** on controller 1.
3. For about four seconds press **A** and **B** in turn as fast as you can, 48 times or more.
4. By the code you have 216 points to give to your players on the next points screen.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 82, 8x16K PRG, 32x8K CHR. NMI $F879, RESET $F800, IRQ $FFFF.

Status: **from code.** Nothing was run.

Buttons: `$68`/`$69` new, `$6A`/`$6B` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Extra points

Bank 0 $ADE0 `and #$C8; cmp #$C8`, needs `$03ED` not 0, `$0377` / 2 = 9, `$0373` = 2. 48 presses (`$04E4`) in 256 frames set `$04E6` = $D8; `$03EA` becomes 216 at $BC45.

All four directions on controller 2 at Reset start a memory test (bank 7 $F84C). A normal controller cannot do that, and it damages saved data.
