# Aoki Ookami to Shiroki Mejika - Genghis Khan (J)

Aoki Ookami to Shiroki Mejika - Genghis Khan (Japan).nes

- MD5: bf98b9850ebbae7330203eae2608422f
- SHA1: 6558695a40272bad9c8b9329c4b24aa5804f85b5
- SHA256: 3e2a834a1941e32ac6ad993441a7caaa06f45c8917abb874cff7d56ef76049ef

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

The script language of this game is explained in [koei/README-script.md](../../koei/README-script.md). `claude-findings/nes/koei/koei.py` decodes all its 1000 routines.

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C0D6, RESET $C000, IRQ $C140.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$6E`/`$6F` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The game is mostly bytecode. The same uses of single buttons as in the American version were found, and nothing else.
