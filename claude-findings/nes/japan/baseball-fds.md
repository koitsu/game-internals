# Baseball (J) (disk)

Baseball (Japan).fds

- MD5: 9c3adab712dc85876e0daa938d298493
- SHA1: 443e74ebb6feeca4bc9d7c3edba2d7de019764b6
- SHA256: 0f0dfa069f58c1eb540dc9c21e71d5ce4dfce57b3a7e5a934e524089ae5d706b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $A0A3. Buttons in `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
