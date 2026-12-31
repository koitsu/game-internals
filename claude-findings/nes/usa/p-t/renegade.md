# Renegade (U)

Renegade (USA).nes

- MD5: acf198e52f55418e4468405702b97558
- SHA1: 8ecba145b7130443b21eb1f509386e6fb15caf78
- SHA256: 184daa53eebb86eb7c61f347217ef3718f67747ed1ce6ba50f56653da0b2a7d2

## Secrets

### Choose where the game starts

You need two controllers.

1. On the title screen hold one direction on **controller 2** and press six directions on **controller 1**:

| Hold on controller 2 | Press on controller 1 | You start at |
|---|---|---|
| **Left** | **Down, Up, Right, Up, Left, Up** | the second place, with motorcycles by the water |
| **Down** | **Up, Down, Left, Down, Right, Down** | the street with the "Kodo" door |
| **Up** | **Down, Down, Up, Up, Right, Left** | the street with the shops |

2. Start the game.

There is only one attempt.

Confirmed: tried in the emulator.

The Japanese version, [Nekketsu Kouha Kunio-kun](../../japan/k-o/nekketsu-kouha-kunio-kun.md), has the same secret.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $FE71, RESET $FE98, IRQ $D600.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $FDAD. new `$F5`/`$F6`, held `$F7`/`$F8`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: a code with both controllers

The same as in the Japanese version, [Nekketsu Kouha Kunio-kun](../../japan/k-o/nekketsu-kouha-kunio-kun.md). On the title screen hold a direction on **controller 2** and press six directions on
**controller 1** (bank 7 $D862, table $D8B6). There is only one attempt.

| Hold on controller 2 | Press on controller 1 | `$0700` / `$0709` |
|---|---|---|
| Left | Down, Up, Right, Up, Left, Up | 0 |
| Down | Up, Down, Left, Down, Right, Down | 1 |
| Up | Down, Down, Up, Up, Right, Left | 2 |

The number is written for both players. It is most likely the **stage where the game starts** (0 is the normal start), from code only.

Seen in MesenCE (26 December 2026): the codes are a **stage choice**. Left code: the second place (motorcycles by the water), Down code: the street with the "Kodo" door, Up code: the street with the shops. The game always started at that place. `$0700` was 1, 2 and 3, one more than the table says.

### Reset

RESET compares `$0102`/`$0103` with $35/$53. No button is involved.
