# Super Mario Bros. 2 (J) (disk)

Super Mario Bros. 2 (Japan) (En) (DV 2).fds

- MD5: f62909ad7125ed94ef0fc1d44164a518
- SHA1: 08927227b6ff67f42e759505d176cd924931bd14
- SHA256: f3ee3d18c3686edc0b77cb3121276b8ba0e91d6f357929c0537d424395f70a1c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $6CE6. Buttons in `$06FC`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
