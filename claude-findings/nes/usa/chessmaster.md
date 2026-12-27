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

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $07FD, RESET $FFEA, IRQ $C05A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80E9, bank 1 $80E9. Buttons in `$2D`, `$061F`, `$0100`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $07FD, RESET $C000, IRQ $C134.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Chessmaster, The (USA) (Rev 1).nes`.
