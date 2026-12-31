# Moero!! Pro Yakyuu '88 - Ketteiban (J)

Moero!! Pro Yakyuu '88 - Ketteiban (Japan).nes

- MD5: f39fe620b93d7244744c4e6031160968
- SHA1: 398db4b5462beac24fb68cffc65e81eff1e1eda3
- SHA256: 17bae5f960bb2e65a39d3a2a398b85c69623063653d98826b9f0963a3852a7f6

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 92, 16x16K PRG, 16x8K CHR. NMI $869A, RESET $8100, IRQ $873F.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8224. Buttons in `$56`, `$5D`, `$01`, `$5B`, `$02`, `$5C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Buttons: `$55` / `$58` held, `$56` / `$59` new, `$5B`-`$5E` the same sorted by team. A test at bank 0 $8817 is switched off (`and #$00`), like one in the American game Bases Loaded II.
