# Daikaijuu Deburas (J)

Daikaijuu Deburas (Japan).nes

- MD5: 13b8206c2e0dcc0532ac355a4a2ee5f8
- SHA1: fa8f9a417161d1731e7f26bbd8ca13dd06963c4f
- SHA256: fdfb8e051b0e2b8e5da04da58cdd63250172f3d3c307028847c96d4b6f84f9d1

## Secrets

### Secret codes after you have finished the game

Three codes that you enter with the direction buttons. They only work after you have seen the ending. The game remembers this in its battery memory. The codes stop working when no saved game is left.

1. Finish the game once and watch the ending.
2. On the title screen, choose the first line (a new game, not the password).
3. While the first page of the opening story is being written, enter one of these codes with the direction buttons of controller 1. Press nothing else in between; every direction counts.

| Code | What you get |
|---|---|
| Up, Down 6 times, Up, Left 4 times, Right 3 times, Down, Up | **MAP SELECT** for one player |
| Left 4 times, Right 4 times, Down, Down, Up, Up, Down, Right, Left | **MAP SELECT** for two players |
| Up, Up, Down, Down, Up, Up, Down, Down | **SOUND SELECT** |

The game goes on with the story first. The hidden screen opens after the last page of the story (**A** turns the pages).

MAP SELECT: choose one of the 25 maps with the direction buttons and press **Start** or **Select**.

SOUND SELECT: choose a number with the direction buttons, press **A** to play it and **B** to stop. **Start** goes back to the title screen.

Confirmed: all three codes were tried in the emulator. The mark for a finished game was set by hand in memory there.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $FB71, RESET $FA13, IRQ $01FD.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 3 $BF13, bank 7 $DC13. Buttons in `$C4`, `$050F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: three direction codes in the opening story

The check is at bank 6 $99D8. It first needs the three marks $44, $70, $53 ("DpS") at `$6500`-`$6502`. They are written at $9919 (mode 4, the ending) and cleared at $9392 when no used save slot is found. The memory at $6000 is kept by the battery (header byte 6 = $42).

Then the list at `$014E` is compared with three lists through the pointers at $9A10/$9A13:

- code 1, $9A16: `08 04 04 04 04 04 04 08 02 02 02 02 01 01 01 04 08 FF`
- code 2, $9A28: `02 02 02 02 01 01 01 01 04 04 08 08 04 01 02 FF`
- code 3, $9A38: `08 08 04 04 08 08 04 04 FF`

(Up=08 Down=04 Left=02 Right=01.) The list must match completely, up to the $FF.

`$014E` is filled at bank 7 $E70B: it stores every new press of a direction in `$C4` (at most 31). This is hook number 11 of the text program ($E73A/$E746). Text 0, the opening story, switches it on with the control code `F2 0B` right at its start (bank 2 $81C7) and off again with `F2 00` after its first page ($81F8).

The result ($99B4) sets the next mode `$0307`: no code = 7 (normal game), code 1 = 6, code 2 = 6 with `$650C` = $80, code 3 = 9. The modes are started through the table at $9102.

- Mode 9 ($9118) prints text $CB (SOUND SELECT, NUMBER; the text is at bank 3 $8000) and runs $9A41: number 0 to $43, A (`$FB67` = $80) plays, B (`$FB66` = $40) stops, Start leaves and restarts the game.
- Mode 6 ($919B) prints text $CC (MAP SELECT, NUMBER) and runs $9A8A: number 0 to $18, Start or Select ends. The number goes to `$650F` and `$6505`, and the game starts there. `$650C` = $80 makes the game read controller 2 on every second turn ($E0FB): two players. That the text numbers $CB and $CC are these two lines was concluded from what the two screens do; the text table was not decoded.

Mode 5 ($9976), the opening, is chosen on the title screen at $945F when the first line is selected.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND SELECT. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): the three marks for a finished game (44 70 53) were put into the battery memory by hand on the title screen. The codes were then typed with the controller from about frame 240 after Start, when the first page began. After the last page of the story came SOUND SELECT (`$0307` = 9), VS MAP SELECT and MAP SELECT (`$0307` = 6), each with NUMBER 00. Without a code the game began as usual. Finishing the game was not tried.
