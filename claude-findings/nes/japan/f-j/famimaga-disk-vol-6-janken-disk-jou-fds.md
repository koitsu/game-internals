# Famimaga Disk Vol. 6 - Janken Disk Jou (J) (disk)

Famimaga Disk Vol. 6 - Janken Disk Jou (Japan) (Disk Writer).fds

- MD5: 638186d22ca0dc03a93d858df1b14e2f
- SHA1: a10379f7f02f97a90d6b165b09b8795a65105189
- SHA256: 3163ed095b24461cd8bd3b322ee28a24736b2767f1dcbdbbe578c4952e3a297d

## Secrets

### Cards that are never used up

Hold **A, B or Down on controller 2** while you play a card with controller 1. The card should stay in your hand. Not tried yet: this comes from reading the game's code.

## Technical details

Status: **read in the code.** Nothing was run.

Pad routine: the controllers are read at file 1 $B89B. Buttons in `$BF`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

File 12. `$31`-`$3A` are the ten places for cards; FF = empty. $B132 runs at the end of playing a card: when `$C7` (held on controller 2) AND C4 is 0, the place `$31` + `$78` becomes FF; with one of these buttons the step is left out. `$C7` is read at file 2 $B8A8 from bit 0 of $4017.
