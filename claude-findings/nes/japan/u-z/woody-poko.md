# Woody Poko (J)

Woody Poko (Japan).nes

- MD5: 2b843f3fa315cdfb004c52b356a0e3f4
- SHA1: 6563503d1eecb06a77691cfda78514c21a62893b
- SHA256: 6d0531e1091fcec1e36b5d7085743f0345e419182fee19f7014e94e51f9933f7

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C05F, RESET $C000, IRQ $C0EF.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C128. Buttons in `$14`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
