# Falsion (J) (disk)

Falsion (Japan).fds

- MD5: 6b66bc1ce131102529f3c487636c08c8
- SHA1: 6f9a562aa1f8652654de42b4b98d9a54cd9c040e
- SHA256: 1de03a3c0fac7cbe111552a05242e6b2339ffe8db31cf54124734641221aefe7

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code, not yet run.**

Pad routine: the controllers are read at file 4 $98C6. `$F5`/`$F6` new, `$F1`/`$F2` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

| Where | What it does |
|---|---|
| File 4 $9590 | Continue menu |
| File 4 $9917 | Title |
| File 4 $B202 | Start pauses |
| File 3 $6484 | Select changes a setting (`$1B`) |
