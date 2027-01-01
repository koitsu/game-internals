# Yuu Maze (J) (disk)

Yuu Maze (Japan).fds

- MD5: 42613d5111887afb804beef0e3f4af0f
- SHA1: 951179bed29b14d6318da64f5836e734181c636b
- SHA256: 0a2005d0e0ac247bba78d5734691570a686ef14cb9b0cefe2eac3ef97cf65198

## Secrets

### Give a life to the other player

Only in a game for two players.

1. One player has lost all lives, and the other has at least one life left besides the one in play.
2. Press **Select** on controller 1.
3. One life goes over to the player who had none, and that player is back in the game.

It works in both directions, but always with controller 1. You can do it again whenever a player is out.

Confirmed: tried in the emulator in both directions; the lives were set to none by hand.

ROUND SELECT is not a secret. It belongs to the ordinary part of the game where you make your own mazes: choose EDIT on the title menu, then EDIT again, and pick one of 5 rounds to change.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### ROUND SELECT

The text is in the file MAIN_PRG at $BCD9, after the texts of the title menu ($BC4A) and of the edit menu ($BC94). The three screens are states 1, 2 and 3 of the list $AB47 (state in `$40`). On the edit menu the first line leads to state 3 (table $BA33 `03 06 06 0A 87 01`), and a round from 1 to 5 there leads to state 4, the editor ($B9C2-$BA17). In all menus Select moves the marker and Start chooses (`$F5`).

### Giving a life

File 19 $646B, called at $6153: only with two players (`$42`) and when Select is new in `$F5`. If `$47` (lives of player 1) is 0, or else if `$48` (player 2) is 0, one life is taken from the other, who must have 2 or more, and that player's state `$0400` or `$0401` is raised by 1.

Seen in MesenCE (31 December 2026), 2P START, round 1, lives 3 and 3: `$48` = 0 by hand, Select: 2 and 1. `$47` = 0 by hand, Select: 1 and 2. Control runs: without Select 3 and 0 stayed; with `$47` = 1 and `$48` = 0, Select did nothing.
