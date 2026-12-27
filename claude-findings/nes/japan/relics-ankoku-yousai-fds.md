# Relics - Ankoku Yousai (disk)

Relics - Ankoku Yousai (Japan).fds

- MD5: 24f045e80d1ff30cec6d9cc1f41764b5
- SHA1: 6bff8cfd463b1eb91aec5bb427c60a84a4db34a8
- SHA256: 1dd5560b21007ad031c2d17dc68b67b8de19e4fa223535e55c1c483fa98adc16

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code, not yet run.**

Pad routine: the controllers are read at file 15 $6748. `$5D`/`$60` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

| Where | What it does |
|---|---|
| File 15 $72F3 | Title: Select moves, Start begins |
| File 15 $7331 | Start pauses |
