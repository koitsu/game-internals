# Hanjuku Hero (J)

Hanjuku Hero (Japan).nes

- MD5: 60e08c13d85400b77b90b9d581f26fce
- SHA1: 6ee60b5177d0ba71cde9d6637bab1114a5586a2d
- SHA256: c2e0caa791f5285490aa81673aeabd4300ad4f7377ccec7238dc801caa63b12b

## Secrets

### Four hidden modes on controller 2

Do this on controller 2 **in the game**, on the map. It also works on the title screen (NEW, CONTINUE), but there only the sound test is of use: when a new game starts, the modes are switched off again. Two buttons are held and let go in turn:

1. Hold **A**. 2. Press **B** too. 3. Let go of B. 4. Press **B** again. 5. Let go of **A** (B stays down). 6. Press **A** again. 7. Let go of B. 8. Press **B** again. 9. Let go of **A**.
10. Now B alone is down. Let go of it and press **one direction** in the same moment.

The direction chooses the mode:

| Direction | Mode |
|---|---|
| **Right** | sound test: Up and Down on controller 2 change the music, Left and Right the sounds |
| **Left** | on the map of the whole country (press **Select** on the near map), one noise in the **microphone** deals out the castles again by chance, and the modes Down and Up are switched on too. After that, A no longer opened the own castle in the test |
| **Down** | the months go by without a stop: each has only 10 days, the show at the end of the month does not come, and month 1 follows month 12 |
| **Up** | four special castles (the last four of the sixteen, each with its own lord, for example ゴブリン) can be used like any other castle once they are yours: **A** opens the menu with しゅつげき (attack). Without the mode you only get the page with information. The castles of your enemies stay closed |

You can enter the code again for another mode; the same direction again switches it off.

Confirmed in the emulator: all four. For Up, one of the special castles was given to the player by hand; whether you can conquer one in a normal game was not tried.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $FE74, RESET $C05D, IRQ $FEFB.

Status: **read in the code; tried in MesenCE.**

`$42`/`$43` new on controllers 1 and 2, `$44`/`$45` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 7 $D4ED, on the title: `$45` is compared with the list at $D578, 00 80 C0 80 C0 40 C0 80 C0 40; staying in the same state is allowed. After the last one the next value, moved up by four bits, changes `$C5` over: Right = $10, Left = $20, Down = $40, Up = $80.

- $10: $D529, music `$C6` to `$E0`, sounds `$C7` to `$E1`.
- $20: bank 6 $A985, a change of the microphone bit while Down on controller 2 is not held calls $A8CB: twelve kings get castles by chance ($D0F1), `$C5` becomes $E0 (modes Left, Down and Up all on) and the program goes on at $CA8D.
- $40: bank 7 $FD0E, the clock `$9B` is set to 1 instead of 6; bank 6 $A115 changes the number of units handled at once.
- $20 or $40: $FD26, the month `$BA` goes from 12 back to 1.
- $80: bank 6 $8E7F, the menu opens also for castles from number $0C on. The castles are `$74FB` to `$750A`, the owner in the low four bits; bit 6 must be set (your own castle, $8E78), with the mode too.

### Test notes

With 6 frames for each step `$C5` became 10, 40 and 80. With Right, Down twice gave `$C6` = 2 and `$E0` = 10. The list was not looked at any more after the title.

Seen in MesenCE (30 December 2026): bank 7 $C1C7 clears `$C5` when a game starts. Code typed on the map of the country: `$C5` = $20; one noise: $A8CB ran, `$C5` = $E0, `$74FC` A1 to A8, `$7506` 00 to 0B; without the code nothing changed. The loop with $A985 runs only on that map. Down: `$C5` = $40 with `$B9` = 1 by hand: `$BA` went 4, 5, 7, 8 and `$B9` began again at 10; without the code the show 今月のイベント came. `$BA` = 12 went to 1. The days ran at the same speed in both, so `$9B` / `$9C` is not the calendar.

Seen in MesenCE (31 December 2026): the castle under the cursor was changed to number $0C by hand at $8E73. Your own castle (EC) without the mode: $9134, only the information page of ゴブリン. With `$C5` = $80: $8E83 and the menu しゅつげき / ステータス. Not your own (AC) with `$C5` = $80: only the information page.
