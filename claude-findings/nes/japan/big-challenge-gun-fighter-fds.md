# Big Challenge! Gun Fighter (J) (disk)

Big Challenge! Gun Fighter (Japan).fds

- MD5: f19def771b919a6ad1b005597b52e5d5
- SHA1: 63b51007f60be5e789127a9e4a4505c1de3e64b3
- SHA256: e563ac5939b1efcc0f5bbf2d419d849991414e7826764cbf06f8b211474c225a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 5 $60EE. Buttons in `$20`, `$21`, `$F5`, `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
