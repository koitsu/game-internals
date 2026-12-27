# Sunsoft Dev Disk Lot - 'K057G06' (J) (disk)

Sunsoft Dev Disk Lot - 'K057G06' (Japan).fds

- MD5: e50df365e0beaefa022e2f6af3b53451
- SHA1: c3358ee809bf5def0344ab7dc3837aea6dbabf66
- SHA256: 157640ff33717665d10783d12963c7d95983fadd466ca3216b15581dcd00cd9d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F8`, `$F5`, `$F6`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
