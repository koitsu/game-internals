# Chester Field - Ankoku Shin e no Chousen (J)

Chester Field - Ankoku Shin e no Chousen (Japan).nes

- MD5: 36ab0a194307722ed6105819a320ddab
- SHA1: 53e0ed5a09f2c5e6c9418ea00c1d847b87e55776
- SHA256: 13a89458ba093c60dd7f6c6dbcdec188db1b8453e13d3cfffcdbc71ffad204b8

## Secrets

### Light in the dark dungeons

You need two controllers.

1. Open the screen where you see your things (which screen it is was not checked). Do not touch controller 1.
2. On **controller 2** press **A + B** together and let go. Then press **A, Right, Left, Up, Right, Left, Down, Up, Right, Down**, one after the other.

Dungeons that are dark without a certain item are now shown in normal colours. Doing it again switches it off.

Not tried yet: this comes from reading the game's code.

### Give up

While you play, hold exactly **A + B + Down** on **controller 2**. The hero dies.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C052, RESET $C000, IRQ $C052.

Status: **from code.** Nothing was run.

Buttons: `$2D`/`$2E` held, `$2F` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Light: bank 3 $9C32, then bank 4 $8BFF; table $8C60, step `$0674`; toggles `$0648`, used at $E89F and $D0DE.
- Give up: bank 4 $8BF2 `lda $2E; and #$23; cmp #$23`, state `$6A` = $10.

Leftover: a level select (bank 4 $8AE1-$8BF1) with no caller.
