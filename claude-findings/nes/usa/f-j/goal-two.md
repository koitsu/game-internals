# Goal! Two (U)

Goal! Two (USA).nes

- MD5: 5cb79a409a6e377a10bd74c51d4879ec
- SHA1: 1979e2d553ee4a9874eed566b51cdc8f883760f4
- SHA256: 231da0ed55ab57c3c35e17a65d90f1d5e3b525244d72e4eaace311f88929bbec

## Secrets

### Music test

A screen called MUSIC TEST, where you can play the game's music.

1. On controller 2, hold **A + B** (no other button).
2. Keep holding and switch the console on, or press **Reset**. Hold for a second or two.
3. On controller 1, **Up** and **Down** choose the piece, **A** plays it, **B** stops it. To leave, press **Reset**.

Confirmed: tried in the emulator.

### Harder opponents

1. On controller 1, hold **A + B + Select + Start + Up** (all five).
2. Keep holding and switch the console on, or press **Reset**. Hold until the first picture appears.

When a computer player gets close enough to go for the ball, they now do it at once, every time. Normally they use only about one of 14 such chances. The colors of one screen change too.

Do not expect many more goals: in the short matches that were tried, the computer did not clearly score more often.

Confirmed: tried in the emulator.

## Technical details

Mapper 118, 8x16K PRG, 16x8K CHR. NMI $DFED, RESET $FC6F, IRQ $E22B.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Tests in MesenCE are noted below.

Pad routine: the controllers are read at bank 7 $EBC1. Buttons in `$5A`, `$05B0`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: music test

The start-up code sets the state to `$4F` = 2, `$50` = 0 (title), reads the controllers once and tests the held buttons of controller 2 at bank 7 $DF11: `lda $5D; cmp #$C0` (A + B). If they match, `$50` = 8.

- First pass of state 8 (table at bank 6 $8108): $8191, only `rts`. In the Japanese version the drawing routine is called here.
- Later passes (table at bank 6 $81B4): $8220, `jsr $DD4B`. This is the loop of the music test: `$5A` holds the new presses of controller 1, `$A9` the number (0 to 8), A plays number + $16, B stops.

The drawing routine with the text MUSIC TEST (letters +$C1 at $DD3D) is still at $DD06, but the two calls that are left go to $DD04 and $DD05, which are `rts`. So the text is never shown.

### Secret: flag $0617

$DF22: `lda $5C; cmp #$F8` (controller 1: A, B, Select, Start, Up) sets `$0617` = $80. It is used in four places:

- bank 6 $8070: writes color $01 into the color table (`$0180`, `$0184`, ...) of one screen.
- bank 3 $812C, $828F and $8540: with the flag, a test of the frame counter `$40` is skipped. Without it, the action after the test happens only in one of 8 or 16 frames. These routines seem to steer the computer's players; that was not checked further.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: MUSIC TEST. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $FCBB: "GOAL2.JALECO"

Seen in MesenCE (26 December 2026): the test opened (`$50` = 8). The words MUSIC TEST and a number are drawn here too; the heading "without a picture" and the remark that the text is missing were wrong.

Seen in MesenCE (26 December 2026): the five buttons at power-on set `$0617` = $80; the title and the menu looked as usual. No match was played.

Seen in MesenCE (26 December 2026): a match Italy against England, twice with the same buttons. In the same time the tackle at bank 3 $854B was chosen 12 times with the five buttons (`$0617` = $80) and 3 times without.

Seen in MesenCE (26 December 2026), repeated with four pairs of matches (the first 13 to 33 seconds of the match clock; Italy against England, a match of two players, Colombia against England, Argentina against Colombia). $8540 runs when a computer player is within 8 units of the ball, $854B when they then go for it: 56 of 56 chances with the five buttons, 5 of 76 without. The goals in the same time showed no clear difference.
