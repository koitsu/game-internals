# Karate Champ (U)

Karate Champ (USA) (Rev 1).nes

- MD5: b35bcb4029a4c8d64499473de06478d3
- SHA1: b2948639948a7db512bf42205788075da3378b7c
- SHA256: 76d3d06e577b2a9468529cbee18ce4d76f3ddc54a289c97094612888e2b49853

Karate Champ (USA).nes

- MD5: 1b53cba878dec333f22b8fc1bbf976a6
- SHA1: e593b2ef7a0da2ffc1e8b176348656391ec9a77b
- SHA256: ba626a6b1868961b571cacaf74569debf12077ecd32b949be26ca1631c71b52f

## Secrets

### A number that does nothing

On the title screen press **Up, Right, Down, Left, Down, Right, Up, Left, A, B** as the first ten buttons. After that every press of **A** raises a number up to 99. But the game never uses this number, so you do not notice anything.

Tried, but it did not work: the number has no effect (found by reading the code, not by a test).

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $82BB, RESET $8033, IRQ $8033.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 0 $81F1. `$1B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: a counter up to 99 on the title screen

On the title screen press **Up, Right, Down, Left, Down, Right, Up, Left, A, B** ($85D1, table $861E). They must be the first ten presses.
After that every press of **A** raises a number with two digits (`$51` `$50`), up to 99 ($85FD). From code only I think it is the **stage or level you start at**; I did not find where it is used.

Both versions (first release and Rev 1) are the same here.

### Read again in the code (26 December 2026)

`$50` and `$51` are cleared ($83F1), counted ($85FD) and read nowhere else in either bank. So it is not the stage or level. It is a leftover; nothing to test.
