# Trog! (U)

Trog! (USA).nes

- MD5: d256518393b65baafbddacc1618e10a6
- SHA1: 72c4a17f5f9cd75d6b6407b001558530711184a3
- SHA256: cd861303a5cfe9c93026351725215847660165280287bf511baaaf78811d7061

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $F008, RESET $C06F, IRQ $C06F.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 5 $85ED, bank 5 $865D. Buttons in `$2E`, `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison that the script found belongs to the fading of the colours, not to a name.
