# Family Composer (J) (disk)

Family Composer (Japan) (Disk Writer).fds

- MD5: dafa190561a2864c248e60f371f8bb35
- SHA1: 30dd0c8b2877acdb8b5dde86b1a6e802e080f440
- SHA256: 6472e4418076942cf032605a56f10b9396abff474673b37c063490025d80ba6f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $E9F7, file 0 $EB35. Buttons in `$00`, `$01`, `$F5`, `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
