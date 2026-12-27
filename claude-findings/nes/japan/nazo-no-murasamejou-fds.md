# Nazo no Murasamejou (disk)

Nazo no Murasamejou (Japan).fds

- MD5: fa04b0b2d99d560e7076198ab72a15d3
- SHA1: 3102abcab2bec46f63e88461f73539b94aa73cbd
- SHA256: af1c7cc0d8be39d2ed9d4790a2860d856d1698376e65ecca669b9be7f3462d48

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
| File 3 $C294-$C49A | Choosing and typing a name |
| File 3 $BDDE | Start |

The name is stored but not compared with a special word.
