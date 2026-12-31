# Goal!! (J)

Goal!! (Japan).nes

- MD5: 24693ed48bfba10a9136000893d7e8f6
- SHA1: 058ae40cf9fdca8f013ad4dd1a2a7aec64da4f8c
- SHA256: d2e11912c7141f3c7e700143143f0e53a3d3fdbafbcfafbbe37bd37c103f4c34

## Secrets

### Music test

A screen with the title MUSIC TEST, where you can play the game's music.

1. On controller 2, hold **A + B** (no other button).
2. Keep holding and switch the console on, or press **Reset**. Hold until the screen appears.

In the music test use controller 1: **Up** and **Down** choose the piece, **A** plays it, **B** stops it. To leave, press **Reset**.

Confirmed: tried in the emulator.

### Harder opponents

1. On controller 1, hold **A + B + Select + Start + Up** (all five).
2. Keep holding and switch the console on, or press **Reset**. Hold until the first picture appears.

When a computer player gets close enough to go for the ball, they now do it at once, every time. Normally they use only about one of 14 such chances. The colors of one screen change too.

Do not expect many more goals: in the short matches that were tried, the computer did not clearly score more often.

Confirmed: tried in the emulator.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $DFD4, RESET $FD05, IRQ $E236.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Tests in MesenCE are noted below.

Pad routine: the controllers are read at bank 7 $EC57. Buttons in `$59`, `$05B0`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: music test

The start-up code sets the state to `$4E` = 2, `$4F` = 0 (title), reads the controllers once and tests the held buttons of controller 2 at bank 7 $DEF5: `lda $5C; cmp #$C0` (A + B). If they match, `$4F` = 8. State 8 of the table at bank 6 $8031 calls $DCEA, which draws the text at bank 7 $DD24 (letters +$C1: MUSIC TEST). The loop at $DD2F plays the pieces.

### Secret: flag $0617

Right after that: `lda $5B; cmp #$F8` (controller 1: A, B, Select, Start, Up) sets `$0617` = $80. The code that uses this flag is the same as in the American version, see [goal-two.md](../../usa/f-j/goal-two.md).

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: MUSIC TEST. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $FD5D: "GOAL2.JALECO"

Seen in MesenCE (26 December 2026): MUSIC TEST opened; `$4F` = 8.

Seen in MesenCE (26 December 2026): the five buttons at power-on set `$0617` = $80; the title and the menu looked as usual. No match was played.

Seen in MesenCE (26 December 2026): a match Italy against England, twice with the same buttons. In the same time the tackle at bank 3 $854B was chosen 8 times with the five buttons (`$0617` = $80) and once without.

Seen in MesenCE (26 December 2026), repeated with four pairs of matches (the first 13 to 33 seconds of the match clock; Italy against England, a match of two players, Colombia against England, Argentina against Colombia). $8540 runs when a computer player is within 8 units of the ball, $854B when they then go for it: 41 of 41 chances with the five buttons, 9 of 117 without. The goals in the same time showed no clear difference.
