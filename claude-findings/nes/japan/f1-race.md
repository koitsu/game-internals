# F1 Race (J)

F1 Race (Japan).nes

- MD5: cd8549debeac55480a4f5c550d25b126
- SHA1: 671f1a0b7023c42a2cf08b2da4bb475cc6f00832
- SHA256: 998189d584533897788e4722b3ece6c7248d39f6d7004b3cc1514335f81f636f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C066, RESET $C000, IRQ $C0D2.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C082. Buttons in `$70`, `$16`, `$6B`, `$6C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
