# Nazoler Land - Soukangou (J) (disk)

Nazoler Land - Soukangou (Japan).fds

- MD5: 2984472dc020f69a0470a76a710225eb
- SHA1: bdde2a8351741f0894c9196a60dc3ee5de00627a
- SHA256: 2b0f8bd58644ee3dfd0fb5de016fe802e6fd96989c021e2fb6694ec5aaceeab7

## Secrets

All of them are in **日本一周ウルトラクイズ**, the fifth game of the menu, in which you travel through Japan and look for seven balls. Be quick with the buttons: there is a time limit, and after a wrong button you must begin again with the first.

### Nagano (ながの): the password for a ball

The game asks パスワードは? and a ball is shown. Press **Down, Up, Right, Up, Left** on the controller. The answer is OK and the ball is yours.

Confirmed: tried in the emulator.

### Takayama (たかやま): 60,000 more money

When you arrive and only WELCOME! is on the screen, press **Down, A, B, Select, Left**. The game says that you have found the hidden command, and you get **60,000**. It works once.

Confirmed: tried in the emulator.

### Okayama (おかやま): who made the hidden commands

At WELCOME! press **Down, Down, Start, Up, Left**. The game answers: "The one who made the hidden commands is me. Yamasaki".

Confirmed: tried in the emulator.

### Kumamoto (くまもと): the programmer on a dolphin

At WELCOME! press **B on controller 2** quickly, **20 times within four seconds**, and touch nothing on controller 1. Another maker speaks: "People call me the programmer who rode on a dolphin! A.T".

Confirmed: tried in the emulator. The same with B on controller 1 gave nothing.

### Tokyo, with all seven balls: say your wish

When you come back to Tokyo (とうきょう) with all seven balls, somebody offers to grant you a wish and tells you to say it. Press any buttons as fast as you can: **at least 8 presses in about four seconds**. Then you are shown the **map of the 3-D MAZE**, the last game on this disk. If you press less, you hear that you have no wish, and that is the end.

Confirmed: tried in the emulator with the seven balls set by hand, with 12 presses and with 4.

In all five tests the journey to the city was changed by hand, so that we arrived there at once.

## Technical details

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F8`, `$F5`, `$F6`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All comparisons belong to counters with several digits and to puzzles whose pieces must be in the right place (`$0720`, `$03F0`).

### The hidden commands of the quiz

The quiz is file 7 of the disk (`NZ5`, side A, loaded at $6000). `$0406` is the city; $6251 jumps through the table $7643.

| City | Number | Code | Buttons | Effect |
|---|---|---|---|---|
| Nagano | $18 | $780D | list $7885: 04 08 01 08 02 | `$0499` = FF (ball) |
| Takayama | $1E | $78FA | list $7972: 04 80 40 20 02 | money + 60000, `$04DE` = 1 |
| Okayama | $31 | $7A1A | list $7A7C: 04 04 10 08 02 | text $49 |
| Kumamoto | $3D | $7B10 | `$F6` = 40 (B on controller 2) 20 times | text $4A |

- The first three count presses in `$0401` (at most 20) and time in `$1B`. A wrong button starts the list again; Down counts as its first button.
- Kumamoto: `$0400` counts 255 frames, and any button on controller 1 ends it.
- Tokyo is city $20. $6160: only if all seven of `$0499`-`$049F` are set. `$0400` counts presses for 255 frames; 8 or more lead to the text $6D10 and the map, fewer to $6D14.
- The three other Nazoler Land disks do not hold these lists.

Seen in MesenCE (31 December 2026): each of the four commands, and a control run with a wrong last button (or with controller 1 in Kumamoto), which gave nothing. The city was written by hand into `$0405` at $697E.
