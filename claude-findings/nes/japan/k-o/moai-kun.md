# Moai-kun (J)

Moai-kun (Japan).nes

- MD5: 61ce9019cb8e94dbe160024d33e6ceb8
- SHA1: 5cb692af3b847ea9b169359c1f8cafbe4d3b43a4
- SHA256: 64867e837925daed9826487d0568c861d66817b7904149534fdc6ba319a376d3

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $807C, RESET $8004, IRQ $80CF.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8186. Buttons in `$00`, `$02`, `$01`, `$04`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison that the script found belongs to the fading of the colours, not to a name.
