# Blodia Land - Puzzle Quest (J)

Blodia Land - Puzzle Quest (Japan).nes

- MD5: dba3c63cfdda3f5a4aabf675a513d2ce
- SHA1: 162ae00ea10e05b9e54234ac237137b8cd179a22
- SHA256: e837bee02317af5de2e8aaba25e40653efb76e69f0ef6a0dda4c4edb03fdccbe

## Secrets

### Choose the world

You need two controllers.

1. Hold **A + B** on **both controllers** and press **Reset**. Keep holding until the picture appears.
2. On the map hold **B** and press **Up** or **Down**: another world.
3. In a puzzle, **Up** and **Down** alone go to another stage. **B** skips the screen between two worlds.

Confirmed: another world was reached in the emulator. The other two come from reading the code; on the map **Up** alone did nothing.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FFB0, IRQ $FFB0.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$EA`/`$EB` held at the start, `$EE` held and `$EF` new in the game. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$E306 and $E30E compare `$EA` and `$EB` with $C0 and set `$F9` = $80. $E4A3 changes the stage `$5C` and the level `$5B`; bank 2 $9A53 skips the screen with `$54` = $0D.

Seen in MesenCE: `$F9` = $80, `$5B` from 0 to 1 and another map.
