# Tennis (J) (disk)

Tennis (Japan).fds

- MD5: a4633a2572302cae0db034e34f6c909e
- SHA1: ac08d53ab452db6f4deccb6ec02f3f9c77b37fe3
- SHA256: 2629e4f99a47faab525b5d757582d10997e8647abdd9fa1ae3737bdb9ffed59e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $A2CE. Buttons in `$1A`, `$01`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
