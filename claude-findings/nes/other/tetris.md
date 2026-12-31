# Tetris (Bulletproof)

Tetris (Bulletproof) (Japan) (Rev 1).nes

- MD5: 31d416ada068b7b7dd1c8b80fa572d66
- SHA1: bc983d162f83b92a72eadb643c6be47531c6dc2a
- SHA256: 4cf37a83b2fdf3e54f672b1e5d676e42f97d98b37cd5aabc14fd84fc4eb94cba

Tetris (Bulletproof) (Japan) (Rev 2).nes

- MD5: 0c3644938c9507ba44184a5c44e76571
- SHA1: bede232928cd6510f2e15fd3758289bce5765465
- SHA256: 326eee81d0bcf31132f00a5ab6d928db03cfac7c80a4ebd02e90a7035cce2202

Tetris (Bulletproof) (Japan).nes

- MD5: d270ecffcc8de9c8672b0839c457e666
- SHA1: 9b63dc621aa10b6c20d31bca9671fddf6934161e
- SHA256: 60a569ff621598b315277ced2b3da74b1ac63229da6d193fb411be906f1cdde3

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $8004, RESET $8000, IRQ $8003.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

The controllers are read at `$8FE0`; the buttons come back in X. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The routine at `$8FE0` gives the buttons back in X. Its callers (`$8066`, `$82A4`, `$84E4`, `$853E`, `$87EA`, `$88A8`, `$9453`, and `$E7C8` through the table at `$FF12`) are menus, names and the game itself; nothing odd was seen.

### Version: Japan, Rev 2

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $8004, RESET $8000, IRQ $8003.

The scan gives the same result as for the first ROM.

### Version: Japan

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $8004, RESET $8000, IRQ $8003.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Tetris (Bulletproof) (Japan) (Rev 1).nes`.
