# Ice Climber (J) (disk)

Ice Climber (Japan) (Disk Writer).fds

- MD5: d37083c78918ce561b1f9bc5e840a8e9
- SHA1: 80b6d16825519979923520eda4ace87f41bb67c2
- SHA256: 9d87b035c5798bb3ddc1a84d124d14ba5f545f3b9127a12214b84bb259e5d6f4

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $74C2, file 0 $7673. Buttons in `$56`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
