# Youkai Yashiki (J) (disk)

Youkai Yashiki (Japan).fds

- MD5: 005ef695370706a815159af89d13609e
- SHA1: 0920f27a5aba23d2e1e88c82e58a714660dcd9ab
- SHA256: efe92b5880211070bde67b3d3e252fe101a1a6942dbe971fc6be2f55324cefb7

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 4 $78FB. Buttons in `$F8`, `$88`, `$90`, `$92`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
