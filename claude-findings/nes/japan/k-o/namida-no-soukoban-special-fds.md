# Namida no Soukoban Special (J) (disk)

Namida no Soukoban Special (Japan).fds

- MD5: 97337c0e5abcd0223ec04ffe7eadba93
- SHA1: 57ee44b79875980363942288d552a63b22d34412
- SHA256: 5eb285c95ff28b20989b6c6903e6e111dc674673cfda6c20c1da8b1b79279805

## Secrets

These use **B + Up** held on controller 2, and nothing else on it. They belong to the puzzle mode, the second line of the title menu.

### Watch the stage played last

On the screen with the door, where you choose the stage number, hold **B + Up** on controller 2. The game goes straight to the stage that was played last and plays your recorded moves again (さいげん ちゅう, "repeating"). It works only when there is one.

Confirmed in the emulator, with the number of the last stage written by hand.

### Repeat your moves

In the puzzle mode, when the game asks after giving up whether you want to try again, hold **B + Up** on controller 2 instead of answering. The stage starts again, and the game plays the moves that it has recorded (さいげん ちゅう).

Confirmed: tried in the emulator.

### Hidden question about saving

In the puzzle mode, on the pages with a choice of A and B after a stage, hold **B + Up** on controller 2. A page セーブめん ("save stage") with a number of three digits appears: A saves (セーブする), B does not (セーブしない). A writes to the disk; what the saved stage is good for was not found out.

Confirmed: tried in the emulator after solving stage 001.

## Technical details

Status: **read in the code; confirmed in MesenCE.**

`$F5`/`$F6` new, `$F7`/`$F8` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code (file SOKO.PRG)

- $AE58 `lda $F8; cmp #$48` in the stage choice: takes the stage number from `$9100`, unless it is 0. $9C8A: when the chosen stage is the one in `$9100`, the puzzle mode sets `$8B` = 1 and repeats the recorded moves.
- $B24F: sets the read pointer back to the start of the recorded moves ($A876) and `$8B` = 1; with `$8B` set the controller is ignored ($A5B9).
- $AFB1, $B03D (only with `$34` = 1, the puzzle mode): go to $B08B, which shows `$A0` as three digits and asks A or B ($B30A); after A it writes with $B4F5.
- $CD66: all four directions held on controller 2 before the title set `$D464` = 1, skip a wait and replace a piece of text. A normal controller cannot do that.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): puzzle mode with side A left in the drive. With `$9100` = 7 written by hand, B + Up at the door went to stage 007 with さいげん ちゅう; without it the door stayed. At the question after giving up, B + Up set `$8B` = 1. Stage 001 was solved with Down, Up, Left, Left, Right, Up, Up, Down, Right, Right; B + Up on the next page showed セーブめん 000, and after A おまちください (please wait).
