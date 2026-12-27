# Clu Clu Land (J) (disk)

Clu Clu Land (Japan) (En) (Disk Writer).fds

- MD5: a1802300b60961f7670f60acebc88842
- SHA1: dc1b3e6c0db8d1ad94c619c310f47a28b7adf884
- SHA256: f6da24248cc9ae41c7afe9204b057b7996c24e510044bd03df09cc1193196f73

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $9BBE, file 0 $A35B. Buttons in `$06`, `$44`, `$00`, `$46`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
