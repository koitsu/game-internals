# Side Pocket (U)

Side Pocket (USA).nes

- MD5: 8a418ee0376dca3cff1eadf33d7671f3
- SHA1: 8e76b30b7ba9d15203b49b77ba2ea97995441a57
- SHA256: 1238f26c688362494a4411db6dd7d1f77efa67fd0c9cda46422795028e157445

## Secrets

### 255 shots

This works only in a game for one player.

1. Start a game for one player. After you have chosen it, a picture is shown for about 8 seconds.
2. While you see this picture, press **Left, Right, Right, B, Right, Left, B, Left, B, Right, Left, B**. These must be the first buttons you press there.
3. Do **not** press **A**. That ends the picture at once, and the code is lost. Wait until the picture goes away by itself.
4. A sound plays, and you have 255 shots.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $CE70, RESET $CDF9, IRQ $CDF9.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 2 $8215. `$08`, `$09`, new `$11`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: a code with 12 buttons

On the screen of bank 5 $BB5B the game counts the presses **Left, Right, Right, B, Right, Left, B, Left, B, Right, Left, B** (table $BB7D). They must be the first presses there; one wrong button blocks the code.
It works only for one player (`$047F` = 0). When it is complete, `$8B` becomes $FF and a sound plays ($B870). `$8B` is the number of **shots you have left**, so this gives you 255 of them.

### Which screen takes the code

Correction: the screen is known now. It is the picture shown at the start of a game after the mode was chosen (picture list $B898 `06 07 08`, by `$047F`; one player = 0).

The loop is bank 5 $B79A-$B897 (called from $B5D4). It calls the code check $BB49 at $B817 and $B865 while a timer runs (`$03FC`/`$03FD`: 300, then 180 frames). A skips the timer. Only at the end ($B875) the game looks whether `$04A3` = $0C and then sets `$8B` = $FF and plays sound $12.

To test: watch `$04A3` go to $0C, then `$8B` = $FF.

Seen in MesenCE (26 December 2026): the code was entered on the picture with WORLD CLASS to CITY CLASS: `$04A3` = $0C, and when the table came `$8B` = $FF.
