# The Chessmaster (U)

Chessmaster, The (USA) (Rev 1).nes

- MD5: f5cdc98638f7d73e30ff9b1753a02574
- SHA1: 049f30a340ab5defd4e9e4d585ce1bf598615976
- SHA256: 139c43f0ad5d40f433b52daacc57a3425da2c87730e8b0fcc5a59abf1f501050

Chessmaster, The (USA).nes

- MD5: 9097e2b66193ec7f8ae7dc5b04238f77
- SHA1: 074db7aa761b4257766f66612cab4cdec79cf086
- SHA256: bb04eb97df1531a1a086dd85d9e3a54b94d667be4880d33bb20ff46ab2d6af7d

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $07FD, RESET $FFEA, IRQ $C05A.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80E9, bank 1 $80E9. Buttons in `$2D`, `$061F`, `$0100`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The pad routine gives the buttons back in A and keeps them in `$0621` and `$0622`. The places that call it were not all read.
