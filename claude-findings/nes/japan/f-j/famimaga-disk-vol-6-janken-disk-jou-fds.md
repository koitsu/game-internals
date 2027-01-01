# Famimaga Disk Vol. 6 - Janken Disk Jou (J) (disk)

Famimaga Disk Vol. 6 - Janken Disk Jou (Japan) (Disk Writer).fds

- MD5: 638186d22ca0dc03a93d858df1b14e2f
- SHA1: a10379f7f02f97a90d6b165b09b8795a65105189
- SHA256: 3163ed095b24461cd8bd3b322ee28a24736b2767f1dcbdbbe578c4952e3a297d

## Secrets

### Items that are never used up

Hold **A, B or Down on controller 2** while you use an item in the dungeon with controller 1: **A** opens the list ITEM, **A** takes the item, and **A** uses it. The item stays in the list, and you can use it again.

Confirmed: tried in the emulator with each of the three buttons. The way into the dungeon was opened by hand there, and the items were given by hand.

## Technical details

Status: **read in the code; confirmed in MesenCE.**

Pad routine: the controllers are read at file 1 $B89B. Buttons in `$BF`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

File 12. `$31`-`$3A` are the ten places for items; FF = empty. $B132 runs at the end of using an item: when `$C7` (held on controller 2) AND C4 is 0, the place `$31` + `$78` becomes FF; with one of these buttons the step is left out. `$C7` is read at file 2 $B8A8 from bit 0 of $4017.

Seen in MesenCE (31 December 2026): the first floor of みずのとう (STAGE 01F) was started by hand (`$30` = 1, and $AB46 changed to jump to $ABFF), and `$31`-`$34` were set to 4. An item used without controller 2: $B138 ran and `$32` = FF. With A, B or Down held on controller 2: $B138 did not run and `$32` stayed 4. With Up held the item was used up as usual.
