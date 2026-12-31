# Hanjuku Hero (J)

Hanjuku Hero (Japan).nes

- MD5: 60e08c13d85400b77b90b9d581f26fce
- SHA1: 6ee60b5177d0ba71cde9d6637bab1114a5586a2d
- SHA256: c2e0caa791f5285490aa81673aeabd4300ad4f7377ccec7238dc801caa63b12b

## Secrets

### Four hidden modes on controller 2

On the title screen (NEW, CONTINUE) use controller 2. Two buttons are held and let go in turn:

1. Hold **A**. 2. Press **B** too. 3. Let go of B. 4. Press **B** again. 5. Let go of **A** (B stays down). 6. Press **A** again. 7. Let go of B. 8. Press **B** again. 9. Let go of **A**.
10. Now B alone is down. Let go of it and press **one direction** in the same moment.

The direction chooses the mode:

| Direction | Mode |
|---|---|
| **Right** | sound test: Up and Down on controller 2 change the music, Left and Right the sounds |
| **Left** | in the game, noise in the **microphone** deals out something by chance to the twelve kings, by the look of it their castles |
| **Down** | time runs six times as fast, and after the last month the calendar begins again instead of ending the game |
| **Up** | you can look into the castles of your enemies |

You can enter the code again for another mode; the same direction again switches it off.

Partly confirmed: in the emulator the code was accepted with Right, Down and Up, and the sound test worked. What Left, Down and Up do comes from the code only.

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
- $80: bank 6 $8E7F, the page opens also for castles from number $0C on.

### Test notes

With 6 frames for each step `$C5` became 10, 40 and 80. With Right, Down twice gave `$C6` = 2 and `$E0` = 10. The list was not looked at any more after the title.
