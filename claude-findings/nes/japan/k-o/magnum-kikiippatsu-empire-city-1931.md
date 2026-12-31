# Magnum Kikiippatsu - Empire City - 1931 (J)

Magnum Kikiippatsu - Empire City - 1931 (Japan).nes

- MD5: c293ed130aee1422db8ef148b38b486c
- SHA1: fec7fd53a49cacd1f056f2d188a0716c4981245e
- SHA256: cb20eeadb7215589b2aa46318a1ca99e4aa249c33b03ec6e2488c1a6e16b1d65

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $E194, RESET $D7A0, IRQ $E21B.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FEE8. Buttons in `$03`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The eight numbers at bank 7 $DB0E are two groups of four that must be right one after the other; they come from the game, not from the buttons.
