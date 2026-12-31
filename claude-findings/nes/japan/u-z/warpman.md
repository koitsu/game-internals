# Warpman (J)

Warpman (Japan).nes

- MD5: 5edec08d550542c2d03fdd4503c29e2e
- SHA1: d83a4b1e060b3f0deddf3798a90beec3f04438ad
- SHA256: 9e11b19c1c7558fa8137b801e55e6e6563cb812b9de5b27c6a3ba8b83299eb46

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C10B, RESET $C040, IRQ $C10D.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C192. Buttons in `$90`, `$12`, `$13`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
