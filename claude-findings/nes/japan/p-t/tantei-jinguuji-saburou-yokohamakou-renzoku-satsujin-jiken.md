# Tantei Jinguuji Saburou - Yokohamakou Renzoku Satsujin Jiken (J)

Tantei Jinguuji Saburou - Yokohamakou Renzoku Satsujin Jiken (Japan).nes

- MD5: f1169746eebb5d228b3ad1c4eaa3acef
- SHA1: 0fb2d1c2a355a3a14876fb4bca477934a565bd6b
- SHA256: cff1844d53e99afcd717bd3075635941098a44d605d0290fe7a30864030a0083

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C1A6, RESET $FF80, IRQ $C1CA.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C0C2. Buttons in `$18`, `$1E`, `$00`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The counting at bank 7 $E4DC moves a cursor over a grid of 3 by 11.
