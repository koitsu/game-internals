# Yuushi no Monshou - Deep Dungeon (J) (disk)

Yuushi no Monshou - Deep Dungeon (Japan) (Rev 1) (Disk Writer).fds

- MD5: 3ec9ffdfc07de369c9faf4de17d4d9e0
- SHA1: c19d3adddc08e79644305f5d08384018f059e6da
- SHA256: 40211ad313b7c986b057400f36e34932291b1a5e8b2e0a76b0dbd464a133df79

Yuushi no Monshou - Deep Dungeon (Japan).fds

- MD5: e01786932621e53e749260d2a4a4b3ee
- SHA1: fd41decd8b9fb5da5d38dd6fec316fc3958eba11
- SHA256: f7344dcf8a9714bf85f315d04cdd747d048103e2796e376b2ec2e8fbcb92b13e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Famicom Disk System image, 2 sides. No mapper.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Yuushi no Monshou - Deep Dungeon (Japan) (Rev 1) (Disk Writer).fds`.
