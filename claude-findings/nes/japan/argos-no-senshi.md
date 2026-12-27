# Argos no Senshi (J)

Argos no Senshi - Hachamecha Daishingeki (Japan).nes

- MD5: ee332e76d1ab78fc0bb60fc639ad21cf
- SHA1: 5e1a2bc557eda5f5341e27d734b4e857ab6b6f1c
- SHA256: a23ec66eed774218611a5fa02b94c6d443696521a17c0d86df86c6cc6e199811

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0F6, RESET $C000, IRQ $C0F6.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 6 $800C. `$28` held, `$2A` changed.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Rygar.

### Result: no secret codes found

| Where | What it does |
|---|---|
| Bank 6 $81CC, $9902 | Start |
| $802F | Select |
