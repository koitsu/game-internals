# Nekketsu Koukou Dodgeball-bu - Soccer Hen (J)

Nekketsu Koukou Dodgeball-bu - Soccer Hen (Japan).nes

- MD5: 7cdf147bc6ae6ca0dbdd5564b9a02f55
- SHA1: 60f23fcdb674b758252aa4d8204335648f0a357e
- SHA256: b08691c144688f16c517681852e5f022ab517d0d228d6356ada48369f267fa10

## Secrets

### Choose the length of a match

1. On the first screen (the title) hold **Select** on controller 1.
2. Press **A** 1 to 9 times: that is the number of minutes.
3. Let go of Select and choose the third line, the practice match for two players. The clock now starts with that many minutes; normal is 2:30. The code does nothing in the two tournament modes.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FF7C, RESET $FFA1, IRQ $E31B.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$D1`/`$D2` new, `$D3`/`$D4` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Match length

Title: $E963 `lda $D3; and #$20`, $E969 `lda $D1; and #$80`, `$F8` bit 0 = 1, `$F9` + 1 (at most 9). $E867-$E889 uses them when bit 7 of `$DD` is set: `$050F` minutes, `$050E` seconds. `$F9` is cleared when the title opens.

Seen in MesenCE (2026-12-26): three presses, clock 3:00 at kick-off.

### Leftover

Debug keys are switched off by the byte $FFF6 = 0. The American version is [Nintendo World Cup](../../usa/k-o/nintendo-world-cup.md).
