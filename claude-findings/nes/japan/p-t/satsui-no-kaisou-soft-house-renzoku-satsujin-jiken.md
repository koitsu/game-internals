# Satsui no Kaisou - Soft House Renzoku Satsujin Jiken (J)

Satsui no Kaisou - Soft House Renzoku Satsujin Jiken (Japan).nes

- MD5: e7cd610d8162933bd91c12a3f69c330e
- SHA1: 309f785f9a0e538d09e41ac54dd5b40707b92edd
- SHA256: 534570d41c9b9a705848bf6b4e62f8e96f66a8934f859b98501269ed6685b2a9

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $CC18, RESET $FFF3, IRQ $CC06.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $CE51. Buttons in `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. Four small routines at bank 15 `$E439`-`$E454` wait until A or B is pressed or let go.
