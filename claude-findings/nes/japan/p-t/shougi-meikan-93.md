# Shougi Meikan '93 (J)

Shougi Meikan '93 (Japan).nes

- MD5: ed5d8d95636f01525ef005b80c290376
- SHA1: ee9702d6c21f8e849ef62c54ea0c16e7bb05997a
- SHA256: 99b157df16f8cbfe4535a44485c556a2de68dc77eb5e7663298d47e7ac9c82b0

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 16x16K PRG, no CHR ROM. NMI $A100, RESET $E100, IRQ $A21D.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 14 $A4C7. Buttons in `$00`, `$18`, `$01`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
