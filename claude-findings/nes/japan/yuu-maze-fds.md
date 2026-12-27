# Yuu Maze (J) (disk)

Yuu Maze (Japan).fds

- MD5: 42613d5111887afb804beef0e3f4af0f
- SHA1: 951179bed29b14d6318da64f5836e734181c636b
- SHA256: 0a2005d0e0ac247bba78d5734691570a686ef14cb9b0cefe2eac3ef97cf65198

## Secrets

No secret was found. ROUND SELECT belongs to the ordinary part of the game where you make your own mazes: choose EDIT on the title menu, then EDIT again, and pick one of 5 rounds to change.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: ROUND SELECT. They can be part of an ordinary menu; no button code that leads to them was found.

### ROUND SELECT

The text is in the file MAIN_PRG at $BCD9, after the texts of the title menu ($BC4A) and of the edit menu ($BC94). The three screens are states 1, 2 and 3 of the list $AB47 (state in `$40`). On the edit menu the first line leads to state 3 (table $BA33 `03 06 06 0A 87 01`), and a round from 1 to 5 there leads to state 4, the editor ($B9C2-$BA17). In all menus Select moves the marker and Start chooses (`$F5`).
