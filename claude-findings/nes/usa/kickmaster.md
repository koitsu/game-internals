# KickMaster (U)

KickMaster (USA).nes

- MD5: 5adabc112c9cbec01a985611c2d3f2d8
- SHA1: e329254370f4a66b110fee46988da585989a586e
- SHA256: 00ad4a0c6612319bb9f918ca36d6e93b4e5d996716c0570a3ec92bd60533881b

## Secrets

### Debug room

A menu where you can start at any stage and round.

1. On the title screen choose OPTIONS, then PASSWORD.
2. Enter **K ! N ! ! !  L ! B B ! ?** and choose **END**.
3. The screen DEBUG ROOM appears. **Up** and **Down** choose STAGE or ROUND, **Left** and **Right** change the number. **A** or **Start** begins the game.

Confirmed: tried in the emulator.

### Raise your level in the pause

1. On the title screen choose OPTIONS, then PASSWORD.
2. Enter **L ! W ! ! G  ! M ! N ! ?** and choose **END**. The game starts at the first stage.
3. In the game press **Start** for the pause. Each press of **B** now raises your level by 1. After level 7 it starts again at 0.

Confirmed: tried in the emulator.

### Leftover: a stage select

The game still has a STAGE SELECT screen, but nothing in the finished game opens it. After the third round you see the staff roll and a password, and the game goes on.

Tried, but it did not work: nothing opens this screen.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F0BB, RESET $F010, IRQ $F7B1.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D980. Buttons in `$1F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: debug room

Options at bank 3 $B83C, password screen at bank 7 $EBC7, check at bank 3 $B645. The check compares the entered signs directly with two fixed lists. Values: A=01 to Z=1A, 1E and 1F are the first two signs of the bottom row. The keyboard is drawn in 7 columns from the table at bank 7 $FF5E: 0 to 9, four signs (34 to 37), B C D F G H J, K L M N P Q R, S T V W X Y Z, then 1E, 1F, 38.

- $B74C = `0B 1F 0E 1F 1F 1F 0C 1F 02 02 1F 1E`: `jmp $B991`, the DEBUG ROOM. `$2C` = stage, `$2D` = round. At the start, stage x 4 goes to `$9A` and the round to `$030C`.
- $B740 = `0C 1F 17 1F 1F 07 1F 0D 1F 0E 1F 1E`: sets `$01A5` = $FF and starts at stage 0. `$01A5` is used at bank 3 $AD0A (pause screen) and bank 4 $BD46; not read further.

### Secret: stage select

Corrected: bank 7 $D1CE to $D1EA calls $A00F when the round `$030C` reaches 3, but with 8K bank 8 at $A000. That is the staff roll ($A960). The STAGE SELECT is $A00F / $A015 of 8K bank 9 (bank 4 $A015 here). The only call of $A00F in the ROM is the one above, so the stage select is unused.

The third item of the options menu is an ordinary sound player.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: DEBUG. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): OPTIONS is right of START on the title. The password K!N!!! L!BB!? opened DEBUG ROOM with STAGE 1 and ROUND 1; Right changed the stage to 2. The two signs 1E and 1F are ? and !. A stage was not started from there.

Seen in MesenCE (26 December 2026): password entered on the screen: `$01A5` = $FF. In the pause B raised `$D3` from 0 to 1, 2 and 7, and LEVEL on the screen with it. Without the password B did nothing.

Seen in MesenCE (26 December 2026): the program was sent to the ending by hand ($CFB9 changed to jump to $D1AA, `$9A` = $1B, round `$2D` = 2). After THE END and Start came the staff roll, a password, and then the first stage with `$030C` = 3. No stage select.
