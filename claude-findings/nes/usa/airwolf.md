# Airwolf (U)

Airwolf (USA) (Acclaim).nes

- MD5: d4e3c510c106cc6b2fdfd92f5b07504c
- SHA1: f801aab1badd514106e2b7ada15e30ce4e802009
- SHA256: 8c2c15cd0bbd0de928e1d2f240080fcc0935a1c33bf94f60d181a73b4f5ad2c7

## Secrets

### Start at mission 10

1. On the title screen hold exactly **B + Up** on controller 2.
2. Press **Start** on controller 1.
3. The game skips the first messages and the briefing says MISSION 10. There are 20 missions.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 2x16K PRG, 16x8K CHR. NMI $CC2C, RESET $CBC3, IRQ $CC39.

Status: **from code; the main code was run in MesenCE.**

Pad routine: the controllers are read at bank 0 $8D43. `$88` (pad 1) / `$89` (pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: start at mission 10

When you begin a new game from the title, **hold B+Up on controller 2** (exactly those two). The game skips the first messages and starts with **mission 10** instead of 1
(bank 1 $CD11: `$80` = 9). There are 20 missions.

Seen in MesenCE: with B+Up held on controller 2 while Start is pressed on the title, the briefing says MISSION 10; without it, MISSION 1.

### Reset

No reset trick.
