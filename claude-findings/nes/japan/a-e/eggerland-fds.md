# Eggerland (disk)

Egger Land (Japan).fds

- MD5: ec94e229cdd700bbdc66d283d0e3801f
- SHA1: 8b84aa9a42046bda2f6b2d16eb1803f41b0e6437
- SHA256: c3c860cce182fe64493b13aecacd16451bcd8368ca98412c12bdcb223735246a

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code, not yet run.**

Pad routine: the controllers are read at file 5 $DEDD.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

The controllers are read only as directions and A, B, Select, Start for menus and play. File 5 $9020 checks Start on both controllers.
