# Final Command - Akai Yousai (J) (disk)

Final Command - Akai Yousai (Japan).fds

- MD5: 31559f43a673a178b2f9498f7ddefc79
- SHA1: c8a2ee105571d0dcc3099f9a96db93f41b31bf5a
- SHA256: 4c93bc5bb80e0904931367ca2f883f3cf4be5d8df1e8d2797a6443f0f968cce8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 5 $DF6C. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
