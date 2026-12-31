# Jimmy Connors Tennis (U)

Jimmy Connors Tennis (USA).nes

- MD5: dbdcf9b09f99dc2c76cb2410ea25f031
- SHA1: 67367a2ff2ef2e19e62494bc4c614498a3802d1c
- SHA256: 7119e93917137e953ebb4b246350eb3d246b3b1959c96636ccf50fc6eeff6053

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C100, RESET $FEE1, IRQ $FF58.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C1B2. Buttons in `$0281`, `$0282`, `$0283`, `$0284`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison that the script found belongs to the fading of the colours, not to a name.
