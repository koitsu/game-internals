# Tanigawa Kouji no Shougi Shinan II - Meijin e no Michi (J) (disk)

Tanigawa Kouji no Shougi Shinan II - Meijin e no Michi (Japan).fds

- MD5: 40009723f37205f9dadafece6b5f6a5e
- SHA1: 3cfff39aaa5e4192ca40c747c8004abc80a7204a
- SHA256: 2204cac2f8b47c6b5a9875603a03f92fe56aa6c2e5f462bc14bd53404a115dab

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $6E4A, file 2 $C2A6. Buttons in `$C4`, `$C5`, `$C6`, `$C7`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
