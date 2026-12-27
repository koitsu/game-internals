# Wrecking Crew (J) (disk)

Wrecking Crew (Japan) (Disk Writer).fds

- MD5: 10c9a2e2defb9364ba902e2b767aa36f
- SHA1: 312662fc1b5c4fcf3baa4097dd2a35472149e592
- SHA256: 7ac9adb2d08197c9b5eedc3a758b9657f56d5ff8a27c8f7842ffbd4602b07017

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $7E4E. Buttons in `$1A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
