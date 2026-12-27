# Galaxian (J) (disk)

Galaxian (Japan) (Disk Writer).fds

- MD5: efe50bb1e2e559a7693fc145fed6a5e4
- SHA1: ef88fd354a2a5a5231bc233088e9008e6fcbbe5b
- SHA256: f3fba972f44af073d01639843191a5f8db11dd88949a1e73c0e6ff2be68b204f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $029A, file 0 $0521. Buttons in `$EF`, `$4C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Reset

The cartridge version has a hidden mode for 45 or 10 Resets ([galaxian.md](galaxian.md)). This disk has the same two tests (`$0115` = 45 and = 10, file offsets $25C6 and $1CAE). Whether they can be reached on the Disk System was not checked.
