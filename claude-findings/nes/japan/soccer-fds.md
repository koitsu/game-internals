# Soccer (J) (disk)

Soccer (Japan).fds

- MD5: 2be4505173df2936b7992030ec4a38e5
- SHA1: cca20a3a0fec86b9295d61aef093741f3e248839
- SHA256: 01e395b3a0a66d7ee62e71b4f5ed7b3c072cda86a0edfa1bdf952fb4635a8417

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $63F8. Buttons in `$F5`, `$16`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
