# I Am a Teacher - Teami no Kiso (J) (disk)

I Am a Teacher - Teami no Kiso (Japan).fds

- MD5: 7fe6aef8d5fd02f0d7ae9c9cfb861f22
- SHA1: f2a35c2e5c5699d6c7bd74de5454f1c9fd9c22bd
- SHA256: f90fb492735c3730a662aeb5412dda9f2acd8704292a76f6e7f549e05b639417

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 5 $79D9. Buttons in `$16`, `$1A`, `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
