# Kekkyoku Nankyoku Daibouken (J) (REV0)

Kekkyoku Nankyoku Daibouken (Japan).nes

- MD5: c96cdacaf89fde3054e22f82af61b102
- SHA1: 8f50d94611a49014d4bca60d8948e0fcd30a8398
- SHA256: eb8c0f21f0db896d673651d173789dedc7df12033d1a352a302a6c7e41f0b239

Kekkyoku Nankyoku Daibouken (Japan) (Rev 1).nes

- MD5: c73b128fbfc31c0900c1a5972a08d54d
- SHA1: e2d7243a7c87eea7d94fb05852522b60a79b7a46
- SHA256: b77d8201f2d5040b42079acf109633fd410996861dc4191b2e202fe13bdd5887

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $F294, RESET $F24A, IRQ $F347.

Status: **from code, not yet run.**

Pad routine: the controllers are read at $F849.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

### Version: PRG1

Same result. The pad routine ($F84C) now also accepts expansion controllers. The checks of the buttons are the same.
