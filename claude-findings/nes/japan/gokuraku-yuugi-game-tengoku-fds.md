# Gokuraku Yuugi - Game Tengoku (J) (disk)

Gokuraku Yuugi - Game Tengoku (Japan).fds

- MD5: 8edb53f104f8eda8636edb98b5041e63
- SHA1: 274b73abcda5f85df9e81f68068c3c31e1cb4dba
- SHA256: 6b423ca49148c53d940942270e0d56407e2aacb02ac512afb46a2c9da3046a9e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F5`, `$F8`, `$F6`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
