# Hitler no Fukkatsu - Top Secret (J)

Hitler no Fukkatsu - Top Secret (Japan).nes

- MD5: bef5aece96b8b0e14b448e96596a5e3f
- SHA1: b86aa7638e70f6cc8d2e276a120089bd7167e057
- SHA256: 5e85993cff95d5f9a952ab2e80582e9fb6f3da0569b10fea0609819b4e85e172

## Secrets

### Go back to the map

1. In an area hold **A + B + Start**. You leave the area and return to the map.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C056, RESET $FFE0, IRQ $C095.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 15 $C191. `$F8` new, `$FA` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Bionic Commando.

### Secret: go back to the map

**In an area hold A+B+Start** ($CC86). You leave the area and return to the map.

### Other checks

| Where | What it does |
|---|---|
| Bank 13 $B90A | A+B makes an object when `$056B` is set. It belongs to the last area and is normal play |

Seen in MesenCE (26 December 2026): the buttons left the first area and showed the map again.
