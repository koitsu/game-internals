# Igo Shinan '92 (J)

Igo Shinan '92 (Japan).nes

- MD5: bc43e9247404ac347cf2c461dc75611d
- SHA1: 35d166821218ed77ff5177e3b286ecf44e75e758
- SHA256: 2171aa6a9fa444a18f3752d3a663c95991dd6721e08e460f0a9d2daf1e9ddb73

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C200, RESET $FFC0, IRQ $C100.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C606. Buttons in `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. The four games of this series (`igo-shinan`, `-92`, `-93`, `-94`) were compared; they read the controllers in the same way.
