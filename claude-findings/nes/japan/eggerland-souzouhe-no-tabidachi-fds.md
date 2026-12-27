# Eggerland - Souzouhe no Tabidachi (disk)

Egger Land - Souzou e no Tabidachi (Japan) (Disk Writer).fds

- MD5: 01da73e5e3c38627e73af19d219fb14a
- SHA1: e6c3c80e7dd9f173ee3013de99a2eb4b9b03f301
- SHA256: 092bd10a2479a1fe1c86c6c628d19d04c0e84198935f6b159be74a7aac7185a8

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code, not yet run.**

Pad routine: the controllers are read at file 0 $B1FA. `$16` new, `$14` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

| Where | What it does |
|---|---|
| File 0 $AAB9, $B25E | Menus: Select, Up or Down moves, Start chooses |
