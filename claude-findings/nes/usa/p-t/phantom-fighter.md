# Phantom Fighter (U)

Phantom Fighter (USA).nes

- MD5: 642f253175fa6a7d320405eda03aec08
- SHA1: be4a1485e82e314a3448779fd903dea9cfb46897
- SHA256: c4c37210e802fe4f1afb4ab789a048925f56ce28d77f7ea13a4d378625f4e390

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FFB0, IRQ $0F00.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $AA51, bank 15 $C185. Buttons in `$1A`, `$19`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

15:$F5C1 moves the cursor of a menu; 2:$9424 and 13:$ACCE count how long Up or a direction is held.
