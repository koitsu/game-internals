# Gremlins 2 - The New Batch (U)

Gremlins 2 - The New Batch (USA).nes

- MD5: 45e667b7b6276144c26bdb2956cc5641
- SHA1: fd6f6210de6e8917bd09613f6da7ed06b91292fb
- SHA256: 504fddf8e5429c16632662c3a042c71532c692e8651a482208e2868f075dcac9

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret. In the emulator only two of the ordinary passwords were tried.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $E2DD, RESET $E3C6, IRQ $E36A.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Run in MesenCE only for the passwords.

Buttons: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The game accepts nine passwords of four pictures (bank 2 $8C1E, compared at $8BA8). Whether the game shows all nine to the player is still open: the nine are stored nowhere else in the program, also not with other numbers for the pictures.

Seen in MesenCE (30 December 2026): with the first password written into `$03E0` by hand the game starts at the beginning, with the ninth in a later room.
