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

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $8004, RESET $8000, IRQ $8003.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8FE0. Buttons in `$30`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: Japan, Rev 2

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $8004, RESET $8000, IRQ $8003.

The scan gives the same result as for the first ROM.

### Version: Japan

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $8004, RESET $8000, IRQ $8003.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Tetris (Bulletproof) (Japan) (Rev 1).nes`.
