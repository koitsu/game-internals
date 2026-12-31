# Tecmo Cup - Soccer Game (U)

Tecmo Cup - Soccer Game (USA).nes

- MD5: 6aebf29791156f7f46e1de87801934e7
- SHA1: 1b66a0255725fe815e62c47f41bc42f3af9c6d6e
- SHA256: a5f59fa2f6ffad288e0fbe48fb21dc66338824869a5f11de6edcbedb5c9445d0

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $8002, RESET $FFC0, IRQ $8002.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $81DC. Buttons in `$0301`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The odd places are ordinary comparisons, not buttons or names.
