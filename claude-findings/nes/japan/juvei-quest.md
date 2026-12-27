# Juvei Quest (J)

Juvei Quest (Japan) (Alt).nes

- MD5: 44e0427cd15d6bd27af0d7e76effda42
- SHA1: 30479a40a44792bc1790fa8cfe2b8303549b7c95
- SHA256: 73a7a9e42efa68974e26bed5b659cb41c7048ac5f17455ba76bfda588042d341

Juvei Quest (Japan).nes

- MD5: 849b424069979461839bf55ffb609f22
- SHA1: 7d41d4c8be37939443d094b1d9f0d2220c3be8f4
- SHA256: 8e307faa864b7ded8072d44c143f753f71a5e5e9f41c89f71b4678065f2baa3e

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

Unused test code of the developers is still in the game, but nothing starts it.

## Technical details

Mapper 19, 16x16K PRG, 32x8K CHR. NMI $FE42, RESET $FF3D, IRQ $FEFE.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 11 $B947, bank 14 $BDD1. Buttons in `$13`, `$11`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Leftover: a debug mode switched off by the byte at bank 15 $C000 = 0: Select + A for pause and single steps (bank 14 $BD9B), B held for no encounters (bank 13 $9D50).
