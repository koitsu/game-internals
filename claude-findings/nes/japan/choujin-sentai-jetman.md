# Choujin Sentai - Jetman (J)

Choujin Sentai - Jetman (Japan).nes

- MD5: 6568be2cdb51cff714b7818d17beed3b
- SHA1: d84a55694b87e636c22149c74fc78f1ff942d204
- SHA256: 6287bd6786c2fa33ae26175470ec804519085b668db2ea7ddd26955506c2745a

## Secrets

### Hard mode with one bar of energy

You start every stage with one bar of energy instead of eight, so one hit is enough to lose.

1. On the title menu put the cursor on the first line.
2. Hold **A + B** and press **Start**.
3. The next menu shows HARD and VERY HARD instead of EASY and NORMAL.

Confirmed: tried in the emulator.

### Restart the game

Hold **A + B + Select + Start** together. The game restarts, as if you had pressed Reset.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C100, RESET $C000, IRQ $C000.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $C35E. `$2A` new, `$2B` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: hard mode with one energy unit

**On the title menu put the cursor on the first item, hold A+B and press Start** (bank 0 $B330).

`$0131` becomes 1. At the start of every stage $CF07 then gives you 1 unit of energy, so one hit is enough to lose.

Seen in MesenCE: the next menu shows HARD and VERY HARD instead of EASY and NORMAL, and the first stage begins with one bar of energy instead of eight.

### Other checks

| Where | What it does |
|---|---|
| $C386 | A+B+Select+Start held together: restart, like Reset |

Seen in MesenCE (26 December 2026): the four buttons restart the game.
