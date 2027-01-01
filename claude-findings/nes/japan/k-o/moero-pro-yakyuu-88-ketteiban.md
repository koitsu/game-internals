# Moero!! Pro Yakyuu '88 - Ketteiban (J)

Moero!! Pro Yakyuu '88 - Ketteiban (Japan).nes

- MD5: f39fe620b93d7244744c4e6031160968
- SHA1: 398db4b5462beac24fb68cffc65e81eff1e1eda3
- SHA256: 17bae5f960bb2e65a39d3a2a398b85c69623063653d98826b9f0963a3852a7f6

## Secrets

None found. All places where the game looks at the buttons were read in the code. Nothing was tried in the emulator. The American game Bases Loaded II is related, and no secret is known there either.

## Technical details

Mapper 92, 16x16K PRG, 16x8K CHR. NMI $869A, RESET $8100, IRQ $873F.

Status: **from code: all places that look at the buttons were read; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8210.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Buttons: `$55` / `$58` held, `$56` / `$59` new, `$5B`-`$5E` the same sorted by team. A test at bank 0 $8817 is switched off (`and #$00`), like one in the American game Bases Loaded II.

The switched-off test at $8817 would set `$42` = 8; the American game has the same code at bank 0 $8771. Bank 11 writes `$58` itself: this is the computer player. Reset ($8100) looks at no buttons.
