# Famicom Mukashibanashi - Shin Onigashima - Kouhen (J) (disk)

Famicom Mukashibanashi - Shin Onigashima - Kouhen (Japan).fds

- MD5: 36cff0a5af56c0642e44d24f2ee7f365
- SHA1: 3b2fd8b47fa92ccc19d443cf56752e13591d46eb
- SHA256: 832f5a0277a6033198f49fbf59a6327f110e4a9cdacb55e1a8cd0c5e3e6384f1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F8`, `$F5`, `$F6`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
