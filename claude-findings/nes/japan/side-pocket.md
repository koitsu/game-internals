# Side Pocket (J)

Side Pocket (Japan).nes

- MD5: b25348ddf62d5b51c3694eec5276c338
- SHA1: 8606ecee84618bae70041672dded7f605860f996
- SHA256: 5954bbe3b716f6a36d3e0279fdb0959af69b214efe37d8367ad676ce9e170f1c

## Secrets

### 255 shots

This works only in a game for one player.

1. Start a game for one player. After you have chosen it, a picture is shown for about 8 seconds.
2. While you see this picture, press **Left, Right, Right, B, Right, Left, B, Left, B, Right, Left, B**. These must be the first buttons you press there.
3. Do **not** press **A**. That ends the picture at once, and the code is lost. Wait until the picture goes away by itself.
4. A sound plays, and you have 255 shots.

Confirmed: tried in the emulator.

## Technical details

Mapper 206, 8x16K PRG, 4x8K CHR. NMI $CE89, RESET $CDF1, IRQ $CDF1.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 1 $99C2. `$08`, `$09`, new `$11`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: a code with 12 buttons

On the screen of bank 0 $95F5 the game counts the presses **Left, Right, Right, B, Right, Left, B, Left, B, Right, Left, B** (table $B617). They must be the first presses there; one wrong button blocks the code.
It works only for one player (`$047F` = 0). When it is complete, `$8B` becomes $FF and a sound plays (the routine after it is the one of the American version). `$8B` is the number of **shots you have left**, so this gives you 255 of them.

### Which screen takes the code

Correction: the screen is known now. It is the picture shown at the start of a game after the mode was chosen (picture list $B332 `06 07 08`, by `$047F`; one player = 0).

The loop is bank 0 $9240-$9331. It calls the code check $B5E3 at $92B1 and $92FF while a timer runs (`$03FC`/`$03FD`: 300, then 180 frames). A skips the timer. Only at the end ($930F) the game looks whether `$04A3` = $0C and then sets `$8B` = $FF and plays sound $12.

To test: watch `$04A3` go to $0C, then `$8B` = $FF.

Seen in MesenCE (26 December 2026): the code was entered on the picture with the four classes: `$04A3` = $0C, and when the table came `$8B` = $FF.
