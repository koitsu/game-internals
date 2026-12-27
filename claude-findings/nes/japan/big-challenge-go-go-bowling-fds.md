# Big Challenge! Go! Go! Bowling (J) (disk)

Big Challenge! Go! Go! Bowling (Japan).fds

- MD5: d8ee9d7e3a4ac2490774c84ce5f9e45a
- SHA1: c0c93462e460423ba85a7eda9638bacaaf7a62fb
- SHA256: 9638a6c03627c8732c23eeffc647eaab4e98aac3038b30939bff81889ba24398

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw a few places where the game looks at several buttons together. On a short look they are ordinary controls (menus, movement, pause or leaving a screen). There may still be a secret that the script missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $66A1. Buttons in `$F5`, `$00`, `$DE`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It stopped at the places listed below; on a short look they are ordinary (menus, movement, pause or leaving a screen). A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Places with more than one button

- file 5 $DCA0: `bit 00; eor (6E),y; rti; and 4C3B,y; cmp (16,x); ora C30B,x`
