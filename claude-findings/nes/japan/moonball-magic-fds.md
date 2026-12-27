# Moonball Magic (J) (disk)

Moonball Magic (Japan) (Disk Writer).fds

- MD5: 03079b875246c2be6c4c9528edfe806c
- SHA1: 35be0744f2fdca94549eade2717897d64d827e91
- SHA256: 98ada6b54c02aaf9321ee1f183ae0af6323a96231dc183cd0b64b96c13e2d194

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 3 $6A9D. Buttons in `$40`, `$41`, `$42`, `$43`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
