# 1943 - The Battle of Valhalla (J)

1943 - The Battle of Valhalla (Japan).nes

- MD5: fd5b7f1d4795005d8a62f074ebcf2e67
- SHA1: 950c2aced4c1d4c47e988f96c77447349f3cb5ab
- SHA256: 678623df3ea111871700ed2e7d05c51f46da2dd36a28947c67ceba163b2c16a8

## Secrets

### Rapid fire

Holding **B** on controller 1 then fires by itself, very fast. You need an extra controller in the expansion port of the Famicom.

1. Plug a controller into the expansion port (as player 2).
2. Hold **B** on that controller while you switch the game on.
3. In the game, hold **B** on controller 1.

Confirmed in the emulator. (The controller in the expansion port was imitated by a script.)

### Leftover

Speed-up and test buttons for the developers on controller 2 are still in the game, but they do not work. The [American version](../../usa/0-9/1943.md) has the same leftover rapid fire.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C226, RESET $C149, IRQ $C235.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 5 $A985. held `$F4` (pad 1) / `$F5` (pad 2), new `$F8` / `$F9`; expansion controller `$9F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: rapid fire with the expansion controller

**Hold B on a controller in the Famicom's expansion port (as player 2) while the game starts up.** From then on, holding B on controller 1 fires by itself:
one shot every 4 frames.

$A99C reads the expansion port ($4017 bit 1) into `$9F`. $F3B4 keeps the B bit of it in `$077F`, once, right after a reset. $A960-$A97F does the rapid fire.

The [American version](../../usa/0-9/1943.md) has the same leftover, but no such controller was sold for the NES.

### Leftover: debug keys on controller 2

$C1C1 (Up: no wait between frames, so the game runs fast), $C1F0 (Left) and others test `$F5`, but $A963 returns before controller 2 is ever read. They cannot work.

### Other checks

A+B together is the normal special attack ($D70C).

### Reset

No reset trick.

Seen in MesenCE (26 December 2026): the emulator run had no controller in the expansion port, so the mark `$077F` = 40 was set by hand. With it, holding B fired a steady stream of shots; without it, holding B fired none.

Seen in MesenCE (26 December 2026): a script answered the reads of $4017 bit 1 like a controller that holds B, from power-on. `$077F` became $40, and holding B on controller 1 fired a steady stream. Without the script `$077F` stayed 0 and holding B fired nothing.
