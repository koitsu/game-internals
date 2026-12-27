# Mahjong (J) (disk)

Mahjong (Japan).fds

- MD5: a09d709abec2e0c96001d7f544f80763
- SHA1: 615659bfea21919e11608031e8fe818a9e02d1e0
- SHA256: 415943a9a9763fd7dc6a0d755fef5ee0ea6e6cbfcdfc8f70e99a5e4375caa7de

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $9D09. Buttons in `$00`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
