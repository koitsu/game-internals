# Moero!! Juudou Warriors (J)

Moero!! Juudou Warriors (Japan).nes

- MD5: abb094ffb0010cc8d550d1860a43ebcc
- SHA1: 8cf9b483898b36a0954930dc840a35e45dfaecb5
- SHA256: ae8b3420be9d8c969c659d4eef8a2b0cb1bbe29b58bea3238f9513c13ae37103

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 72, 8x16K PRG, 16x8K CHR. NMI $D01A, RESET $FFC1, IRQ $D019.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $D717. Held buttons in `$07` and `$08`, new ones in `$09` and `$0A`, repeated ones in `$0B` and `$0C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- Bank 0 $90FD: A + B with Up, Down or Right, and B with a direction, are the throws. The three with A + B need a technique that your fighter has (`$57`) and enough strength. That is the normal play.
- Left over: at bank 0 $810D Select held would set `$B1` = 3 and a mark in `$34`. What it was for is not certain, perhaps to end a fight at once. No call to it was found, so it cannot be used.

The other uses are ordinary: the menus, the name and the password.
