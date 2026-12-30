# Shin 4 Nin Uchi Mahjong - Yakuman Tengoku (J)

Shin 4 Nin Uchi Mahjong - Yakuman Tengoku (Japan).nes

- MD5: 750dd86ace933a6fdc76ee1cfff888ca
- SHA1: 343124037a09358a094fec0c29467d5f855e90dd
- SHA256: d239c541e4109535de6de33dd1bf1d87bc118e67776c0239cb396bba28b671a5

## Secrets

### The computer plays for you

Where you choose the opponents, before you have chosen the first, hold exactly **B + Select** or exactly **B + Start**. By the code you now choose a character for your own seat too, and the computer plays it.

Not tried yet: this comes from reading the game's code.

### Clear the records

On the screen with your results hold exactly **A + B + Select + Start + Down**. By the code the records are erased.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 5, 16x16K PRG, 16x8K CHR. NMI $DA00, RESET $FF61, IRQ $F43A.

Status: **from code.** Nothing was run.

Buttons: held value from $F52A in `$EA`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Where the codes are

Bank 13. Own seat: $A666 `cmp #$60` sets `$61BA`, $A66A `cmp #$50` sets `$61B7`; only when `$61D5` = 1. The difference between the two is not known. Records: $8FE4 `cmp #$F4`, asked twice, then $80BF.
