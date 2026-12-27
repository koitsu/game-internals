# Sunsoft Dev Disk Lot - 'J226I22' no. 3 (J) (disk)

Sunsoft Dev Disk Lot - 'J226I22' no. 3 (Japan).fds

- MD5: 91711f057e3e7ba9e45ed6ec781c6f84
- SHA1: d4af81b804b4b7ecfc05293d414d64686e16c70c
- SHA256: 428e64ed3f7ee99174cb782864d265e1e01fa60e6353602ec69bfa209bcf5cf1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$21`, `$3F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
