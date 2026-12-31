# Power Soccer (J)

Power Soccer (Japan).nes

- MD5: 617ef5fafa00ce4f9b68cbdd3419b73b
- SHA1: 32b04ff3d173a972ffb7f55071baa80f5d7acda9
- SHA256: 08693c69436cd3ddafdc710d0a025f14c3710d834eed60fa65112bdad13099ae

## Secrets

### Passwords

All passwords are in a list in the game. They are ordinary ones, which the game gives you as you go on; there is no special word between them.

6743862, 1618674, 5764285, 3785656, 1772458, 8459410, 6761652, 3390212, 4158477, 7464111

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8062, RESET $8004, IRQ $8004.

Status: **read in the code.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8467. Buttons in `$15`, `$00`, `$EC`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 0 $8969 compares the seven digits at `$070B` with the list at $89AF, 8 bytes each. The first byte gives the place in the game: its low half goes to `$0701`, the rest to `$0702`-`$0704`. The first entry of the list is 0000000.
