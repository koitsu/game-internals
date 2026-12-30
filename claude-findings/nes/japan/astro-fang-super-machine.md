# Astro Fang - Super Machine (J)

Astro Fang - Super Machine (Japan).nes

- MD5: 1046d9fac837e3cb082eb3042884cbbb
- SHA1: a7097bcce4c3a7d4d3e845819b07e6106dd455e3
- SHA256: 377f8c0d248168256edd968eb949a5c85eb73c2acadb9b50f633cefe91570d86

## Secrets

### Stage select

1. As soon as the title screen appears, press **Up, Up, Down, Down, Up, Down, Down**, then **A** or **B**. These must be your first buttons.
2. Press **Start**.
3. When the map of the road is shown, **Select** changes the stage (6 stages) and **A** begins.

Confirmed: tried in the emulator.

### Never run out of fuel

Use **B** as the last button of the same code. You also get the stage select, and an empty gauge no longer ends the game.

Partly confirmed: the game accepted the code in the emulator. The effect on the gauge comes from reading the code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F4ED, RESET $F8F6, IRQ $F003.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$15` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 4 $A283 compares the first eight presses (`$00`-`$07`) with the table $A2A6. A stores 1 in `$60`, B stores 2. Stage select: $C878, stage `$58` (0 to 5). Gauge: bank 5 $B04D and $B0C6 test `$60` = 2.

Seen in MesenCE: `$60` = 2, and Select led to another map and another landscape.
