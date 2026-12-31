# Chester Field - Ankoku Shin e no Chousen (J)

Chester Field - Ankoku Shin e no Chousen (Japan).nes

- MD5: 36ab0a194307722ed6105819a320ddab
- SHA1: 53e0ed5a09f2c5e6c9418ea00c1d847b87e55776
- SHA256: 13a89458ba093c60dd7f6c6dbcdec188db1b8453e13d3cfffcdbc71ffad204b8

## Secrets

### Light in the dark dungeons

You need two controllers.

1. While you play press **Select**. The screen with VITALITY, EQUIPMENT and ITEM opens. Do not touch controller 1.
2. On **controller 2** press **A + B** together and let go. Then press **A, Right, Left, Up, Right, Left, Down, Up, Right, Down**, one after the other. Nothing shows that it worked. Press **Select** on controller 1 to go on.

Dungeons that are dark without a certain item are now shown in normal colours. Doing it again switches it off.

Confirmed: tried in the emulator. The dungeon was chosen by hand: it was black without the code and in colours with it.

### Give up

While you play, hold **A + B + Down** on **controller 2**. The hero dies and the title screen comes back.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C052, RESET $C000, IRQ $C052.

Status: **from code; both codes were run in MesenCE.**

Buttons: `$2D`/`$2E` held, `$2F` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Light: bank 3 $9C32, then bank 4 $8BFF; table $8C60, step `$0674`; toggles `$0648`, used at $E89F and $D0DE.
- Give up: bank 4 $8BF2 `lda $2E; and #$23; cmp #$23`, state `$6A` = $10.

### Emulator notes

- Light: $8BFF runs only on the screen that Select opens; outside it the same buttons do nothing. The code gave `$0648` = 1, a second time 0. Nothing was set by hand for this.
- Its effect: outdoors, `$057E` = 3 (dungeon) and `$3C` = 5 (inside) were set by hand. Without the code `$0617` = $B8 and only the hero is visible; with it `$0617` = $88 and the room is visible. $E892 makes only dungeons with `$05A3` of 2 or more dark, and not if bit 1 of `$59` is set (the item).
- Give up: `$6A` = $10, the hero falls, then the title. Other buttons on controller 2 may be held too ($8BF4 looks only at these three).

Leftover: a level select (bank 4 $8AE1-$8BF1) with no caller.
