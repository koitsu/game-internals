# Wayne Gretzky Hockey (U)

Wayne Gretzky Hockey (USA).nes

- MD5: f5ff87b114760efd819e4efc2221a890
- SHA1: 9a9efed5e3dae3461e9e10e0b79feaeb293ab927
- SHA256: 95ff315e7ad7cda22d7b2603181f3a29c80f17d686ebd4a1d1e0bfcbc144c470

## Secrets

### Extra special thanks

The first screen after switching on shows the copyright and the makers. While it is there:

1. Hold exactly **A + B + Select + Up + Left**.
2. Let go, then hold exactly **A + B + Start + Down + Right**.

A second page appears: EXTRA SPECIAL THANKS TO THE FOLLOWING, with eight names and "AND OF COURSE CRICKET". It works on controller 1 or 2. The first page stays only a few seconds, but you may hold the first buttons from the start, and after them the game waits longer.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C10A, RESET $C000, IRQ $C378.

Status: **read in the code; tried in MesenCE.**

`$5C`/`$5D` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 0 $94DA waits for `$5C` or `$5D` = $57, $94F1 for $AB, then jumps to $C50D; `$52` is the time left. Where's Waldo, also from Bethesda, has the same two steps.

### Test notes

$57 was held from the start for 100 frames, $AB later for 60; the second page appeared. After the title music had begun the code did nothing.
