# Magnum Kikiippatsu - Empire City - 1931 (J)

Magnum Kikiippatsu - Empire City - 1931 (Japan).nes

- MD5: c293ed130aee1422db8ef148b38b486c
- SHA1: fec7fd53a49cacd1f056f2d188a0716c4981245e
- SHA256: cb20eeadb7215589b2aa46318a1ca99e4aa249c33b03ec6e2488c1a6e16b1d65

## Secrets

### Choose the stage where you begin

You need two codes, one after the other. The game never says that they are right.

1. Press **Start** on the title. The page with START and CONTINUE comes.
2. Go to CONTINUE with **Select** and press **Start**.
3. Enter **8E3B**: **Left** and **Right** move the mark, **A** takes the character, **B** takes the last one back. Press **Start**. You come back to the page with START and CONTINUE, just as after a wrong password.
4. Choose CONTINUE again, enter **A57D** and press **Start**. You come back once more.
5. Leave the mark on START. Press **A** once for every stage that you want to skip, and **B** once for every part of it. Nothing shows your presses, so count them.
6. Press **Start**.

Example: **A** 3 times and **B** 2 times begins at 4-3. There are 5 stages with 8 parts each: **A** 0 to 4 times, **B** 0 to 7 times. One press more goes back to 0.

Any other password between the two codes, or the codes in the other order, and you have to start again with 8E3B.

Confirmed: tried in the emulator with 4-3. Without the codes, and with the codes in the wrong order, the same presses began at 1-1.

### Make your own password

A password has four characters, each 0 to F. You can make one for the beginning of stage 2, 3, 4 or 5:

- Characters 1 and 4: anything you like.
- Character 2: character 4 plus the number of the stage. Count on from F to 0: with E as character 4, stage 3 is 1.
- Character 3: F minus character 1.

The simplest ones are **02F0** (stage 2), **03F0** (stage 3), **04F0** (stage 4) and **05F0** (stage 5).

These are the same passwords that the man at the car gives you after each stage.

Confirmed: 05F0 was tried in the emulator, and 06F0 was refused; the rule is from the code.

### The key to the real end

If you only play through, the last enemy of stage 5 says YOU CAN'T KILL ME, BYE BYE, and stage 5 begins again. To fight him you need a small yellow **key**:

1. After you have shot an enemy, a yellow wooden box can lie on the street. Shoot it. It breaks, and something comes out.
2. From stage 3 on, this can be the key. Chance decides, about one time in eight.
3. Shoot the key. The high score at the top right turns yellow. Now the real last fight comes after stage 5.

The two codes above give you this at once if you begin at stage 3 or later.

Confirmed: tried in the emulator; the box, the key and the end of stage 5 were brought about by hand.

### The invisible vest

In each of the first seven parts of a stage there is one invisible spot.

1. Wait until a yellow wooden box lies on the street. **Do not shoot it.**
2. Move the crosshair over the picture. At the right spot it turns **yellow**.
3. Shoot there. A grey vest appears, and it stops bullets for you: 1 hit in stage 1, 2 hits in stage 2, and so on.

The spots in stage 1:

| Part | Where |
|---|---|
| 1-1 | on the wall above the door with the light blue sign, just below the second row of windows |
| 1-2 | at the foot of the dark red wall, just left of the small boxes |
| 1-3 | the window with the blind up, above the red door |
| 1-4 | the left edge of the building behind the pile of boxes, at half the height of the pile |
| 1-5 | the bare wall between the second and the third window, between the two rows of windows |
| 1-6 | the left edge of the yellow house, just above and to the left of its door |
| 1-7 | the middle window of the green house, above the pile of boxes |

Without a box on the street nothing happens there.

Confirmed: all seven were tried in the emulator; the box was put there by hand. The number of hits is from the code. The spots are the same in the other stages, but only the pictures of stage 1 were looked at.

### The two secret numbers

These are not passwords.

1. Before the first stage the man at the car says "secret" and a number of four digits. It is a different one in almost every game. Write it down.
2. After the last fight the picture on the wall turns into a second "secret" number.

The two numbers together are always **10000**, for example 1126 and 8874. So the second number shows that you really finished that game without switching off. Perhaps it was for a contest; the game itself does not use it.

Confirmed: tried in the emulator; the end was brought about by hand.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $E194, RESET $D7A0, IRQ $E21B.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 7 $FEE8. Buttons in `$03`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The two codes

- Bank 7 $D9BA is the page of the password. The four digits (0 to F) go to `$16`-`$19`. On Start ($DA6A), `$EC` chooses the list: 0: $DB0E (08 0E 03 0B), 1: $DB12 (0A 05 07 0D). If all four are equal, `$EC` goes up by 1 and the program returns to the menu. If not, `$EC` = 0 and the digits are checked as an ordinary password ($DB16).
- The menu is $D8FA. Only if `$EC` = 2, A ($80) adds 1 to `$C6` (0 to 4, $D97B) and B ($40) adds 1 to `$C7` (0 to 7, $D96C).
- START ($D99D): if `$EC` = 2, `$C6` and `$C7` stay and `$C5` = 0; if not, they are set to 0. $D81A and $D833 copy them to `$54` (stage) and `$57` (part).
- From stage 3 on, the codes also set `$80` to $FF ($D822). In the normal game the key does that (see below).

An earlier version of this file said that the eight numbers come from the game and not from the buttons. That was wrong.

Seen in MesenCE (31 December 2026): 8E3B: `$EC` = 1; A57D: `$EC` = 2; A x3, B x2: `$C6` = 3, `$C7` = 2, and the game began with 4-3 on the screen. Control runs: A57D and then 8E3B: `$EC` = 0, then 1, `$C6` = `$C7` = 0, 1-1. No code: 1-1.

### Passwords and secret numbers

- After a stage ($DB38) bank 7 $FDB8 makes the password from the counter `$CB`: low half, high half + stage + 1, 15 - low half, high half (`$54` is already the next stage, counted from 0). $DB16 checks it: third = 15 - first, second - fourth = 2 to 5.
- The opening ($D804) calls $FD47. It adds two words of the program ($D7A0 + `$CB`, $D7A0 + 2 x `$CB`), takes the rest after dividing by 10000, and keeps it in `$23`/`$24`. After the last fight ($DB56) $FD97 shows 10000 (at $FF83) minus this number. `$23`/`$24` are used nowhere else.

### The box, the key and the vest

- `$74` is the thing on the street: 1 the box, 2 the vest, 3 to 8 other things, 9 the key. When the box is hit, bank 5 $B3BF takes one of eight from the table $B645 (00 03 04 05 03 06 07 08) by the frame counter `$22`. For 00 it is the key if `$80` is 1, and nothing if `$80` is 0 or $FF ($B410).
- `$80` becomes 1 after stage 2 ($D8C5), or with a password for stage 3 or later ($D82B). Hitting the key: $EEF1, `$80` = $FF. After part 8 of stage 5 ($D886): `$80` = $FF: the last fight ($DBDB); if not, the message and stage 5 again ($D8CC).
- The spots: bank 7 $CB52, for each part the place in the street (two bytes), the height and a byte that was not understood: B4 02 67, 0B 02 A7, 0B 03 4A, EC 02 90, 2C 01 27, 08 02 78, 34 00 34. $F0D1 compares them with the shot, 8 x 8 points, only while `$74` = 1 and `$84` = 0. Then $EE92 sets `$5B` = stage and `$84` = 1. A hit takes 1 from `$5B` instead of a life ($F2BE).

Seen in MesenCE (31 December 2026): 05F0: `$54` = 4, 5-1. Opening number 1126, after the last fight 8874. End of stage 5 with `$80` = 0: YOU CAN'T KILL ME, and 5-1 again; with `$80` = $FF: the last fight. Box, key (the table filled with 9 in memory, `$80` = 1 by hand): `$80` = $FF and a yellow high score; control with the unchanged table: another thing came out. Vest: `$5B` = 1 in parts 1 to 7; control runs beside the spot, and on the spot without a box: `$5B` = 0.
