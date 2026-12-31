# Namida no Soukoban Special (J) (disk)

Namida no Soukoban Special (Japan).fds

- MD5: 97337c0e5abcd0223ec04ffe7eadba93
- SHA1: 57ee44b79875980363942288d552a63b22d34412
- SHA256: 5eb285c95ff28b20989b6c6903e6e111dc674673cfda6c20c1da8b1b79279805

## Secrets

These use **B + Up** held on controller 2, and nothing else on it.

### Back to the stage played last

On the screen where you choose the stage number, hold **B + Up** on controller 2. The game goes straight to the stage that was played last. It works only when there is one.

Not tried yet: this comes from reading the game's code.

### Repeat your moves

In the puzzle mode, when the game asks after giving up whether you want to try again, hold **B + Up** on controller 2 instead of answering. By the code the stage starts again and the game plays the moves that it has recorded.

Not tried yet: this comes from reading the game's code.

### Hidden question about saving

In the puzzle mode, on the pages with a choice of A and B after a stage, hold **B + Up** on controller 2. A page with a number of three digits and the choice A or B appears; A writes to the disk.

Not tried yet: this comes from reading the game's code.

## Technical details

Status: **read in the code.** Nothing was run. The game was only started in MesenCE; a saved player is needed to get further.

`$F5`/`$F6` new, `$F7`/`$F8` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code (file SOKO.PRG)

- $AE58 `lda $F8; cmp #$48` in the stage choice: takes the stage number from `$9100`, unless it is 0.
- $B24F: sets the read pointer back to the start of the recorded moves ($A876) and `$8B` = 1; with `$8B` set the controller is ignored ($A5B9).
- $AFB1, $B03D (only with `$34` = 1, the puzzle mode): go to $B08B, which shows `$A0` as three digits and asks A or B ($B30A); after A it writes with $B4F5.
- $CD66: all four directions held on controller 2 before the title set `$D464` = 1, skip a wait and replace a piece of text. A normal controller cannot do that.
