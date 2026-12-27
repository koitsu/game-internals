# Akuma no Shoutaijou (J)

Akuma no Shoutaijou (Japan).nes

- MD5: 843bd802d37a6ec5c74df86c69cac4b9
- SHA1: 1af3e9e57063f971aa05cf7dfe43b71b4c82176d
- SHA256: d65c4c62221d9e504f104906412fe85faa01683eb9e817d53ef1d6f0b18e0b3d

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $ECC7, RESET $E800, IRQ $EB49.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $EB83. new `$F5`/`$F6`, held `$F7`/`$F8`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
The word INVITE at $C656 marks saved games: the game compares it with its cartridge RAM ($C642).

### Reset

No reset trick.
