# Karate Champ (J) (disk)

Karate Champ (Japan).fds

- MD5: ea2e0c2dd52a2d44bed229810c3da05c
- SHA1: 6481d88145639ef0e2b827c3b94f6454facfb017
- SHA256: bc52ce27e21f400e4304fa0fb24abfe680f103bb0fc93618a6ef49cb85b76bed

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $615B. Buttons in `$10`, `$2D`, `$2E`, `$11`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
