# Gremlins 2 - The New Batch (U)

Gremlins 2 - The New Batch (USA).nes

- MD5: 45e667b7b6276144c26bdb2956cc5641
- SHA1: fd6f6210de6e8917bd09613f6da7ed06b91292fb
- SHA256: 504fddf8e5429c16632662c3a042c71532c692e8651a482208e2868f075dcac9

## Secrets

None found. A script searched the game's code for unusual button checks, and the places that it found were read. The rest of the code was not read, so there may still be a secret.

The passwords are not secret: when you have lost all your hearts, the GAME OVER screen shows the one for the place that you reached. There are nine, in the order of the game: **GBQK**, **BVKF**, **DXNH**, **CGMW**, **NJTD**, **ZFPJ**, **SHMC**, **VLBB**, **NXRD**. The first one is for the beginning.

Confirmed: in the emulator the GAME OVER screen showed all nine. The place reached was set by hand for this.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $E2DD, RESET $E3C6, IRQ $E36A.

Status: **the unusual button checks that the script found were read in the code; no secret found.** Run in MesenCE for the passwords.

Buttons: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The game accepts nine passwords of four letters (bank 2 $8C1E, compared at $8BA8). The place reached is `$F2`: 00, 02, 04, 06, 0A, 0C, 10, 12, 16 (list at bank 7 $CA35).

Seen in MesenCE (30 December 2026): with the first password written into `$03E0` by hand the game starts at the beginning, with the ninth in a later room.

Seen in MesenCE (31 December 2026): all hearts lost in the first stage: GAME OVER, CONTINUE, END, PASSWORD GBQK. With `$F2` set by hand to each value of the list at $C8C9, just before that screen, the other eight were shown. BVKF written to `$03E0` starts the game at an elevator.

The sound test of the [Japanese version](../../japan/f-j/gremlin-2-shinshu-tanjou.md) (A + Start held) is not in this one: the button test that stands before the start of the stage in the Japanese ROM (bank 7 $C7D5) is missing here ($C7D1 to $C7D5).
