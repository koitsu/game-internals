# Igo Shinan '94 (J)

Igo Shinan '94 (Japan).nes

- MD5: 8e6e304ede55ecaac5abe433858c7f5f
- SHA1: 1b8616cc0f9eade14369e7854a68cf9019ec4167
- SHA256: d437251a778bb5bfed11ab7f295c0baf99b8729eac4877c115545a106274d315

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C200, RESET $FFC0, IRQ $C100.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C606. Buttons in `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. The four games of this series (`igo-shinan`, `-92`, `-93`, `-94`) were compared; they read the controllers in the same way.
