# Totsuzen! Macchoman (J)

Totsuzen! Macchoman (Japan).nes

- MD5: 02648931d5a014302131b758108ca655
- SHA1: 5e7543547012c062ffe9637d81481af7462837e9
- SHA256: 20b0148f8ea726cce3ad76f7cdcf3103ccae4377dadac95a9e4b09da3350c9a2

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $D902, RESET $C080, IRQ $FFF9.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D950. Buttons in `$06`, `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 `$CE26`: Select uses an item. Bank 7 `$D413`: B, and Up together with it, are moves of the hero.
