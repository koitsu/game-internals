# Heisei Tensai Bakabon (J)

Heisei Tensai Bakabon (Japan).nes

- MD5: f04d3a4a4eea211186b8deabb66ab2d4
- SHA1: 58bf2b4fb198af56d09f0001f678ee6ed67f17b9
- SHA256: a3f74b5908c43055ef2a94bc7037b521e50459d3989e65ba86116ba139148284

## Secrets

### Restart the game

1. Hold **Start** and press **Select**. The game restarts, as if you had pressed Reset.

Confirmed: tried in the emulator.

## Technical details

Mapper 210, 8x16K PRG, 16x8K CHR. NMI $E80E, RESET $E7B2, IRQ $E7B2.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $EC0F. `$0A` new, `$08` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: restart

**Hold Start and press Select** ($E876). The game jumps to $E7B2, the same place as the Reset button.

Seen in MesenCE (26 December 2026): the game restarts.
