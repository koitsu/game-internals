# Arumana no Kiseki (disk)

Armana no Kiseki (Japan).fds

- MD5: b061feaaa5c1fd201cc219956ba636ea
- SHA1: 5e3eb1653b1a6d90a97ac2ed2f061d99d42a3463
- SHA256: 5497be7d82ca19d9af6317486c8c9a10f09c27aee731a1d9eb666d1265d4748d

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code, not yet run.**

Pad routine: the disk system BIOS reads the controllers. `$F5`/`$F6` new, `$F7`/`$F8` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

| Where | What it does |
|---|---|
| File 0 $CB26 | Start pauses |
| File 0 $D7E0 | Hold Select to leave a scene |
| File 0 $D8FD | Continue menu |
| File 0 $D952 | Title |
