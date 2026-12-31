# Perman (J)

Perman (Japan).nes

- MD5: 1b9f650a256e13eca0a4c12603a3c58e
- SHA1: 2d3293b8ae2ff4ef0eced2cbd88e5cec7ed189ff
- SHA256: f159eaa1756b3f007595b54b090d2cd806040a9a52e241459c6d20600d5345cc

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 32, 8x16K PRG, 16x8K CHR. NMI $EF26, RESET $EE2C, IRQ $EE2C.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F462. Buttons in `$DD`, `$01A2`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
