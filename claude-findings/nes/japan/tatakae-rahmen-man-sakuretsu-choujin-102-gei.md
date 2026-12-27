# Tatakae!! Rahmen Man - Sakuretsu Choujin 102 Gei (J)

Tatakae!! Rahmen Man - Sakuretsu Choujin 102 Gei (Japan).nes

- MD5: 0ebc804eb4823672814aa8566a6f6954
- SHA1: 822b0d08c3a572dc1d67687ccbf42e3e3abb82d6
- SHA256: 4a7f21db2c56277b85d5c14b3ec26f93f2f69cde826e37b6dfbcb6f7283ba929

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 155, 8x16K PRG, 16x8K CHR. NMI $C01C, RESET $8000, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D394. Buttons in `$03CD`, `$18`, `$03CC`, `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
