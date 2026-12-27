# Nazo no Kabe - Block Kuzushi (J) (disk)

Nazo no Kabe - Block Kuzushi (Japan).fds

- MD5: 604356017ab4f240ba28b84029723a46
- SHA1: 2e22b4fb1663960dcb3003147d21f31d8a7f8ef6
- SHA256: c62d5bcea8d7cbc85df302d2db05a60d800d5a0509dd75a1a31c4820c41c85f6

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
