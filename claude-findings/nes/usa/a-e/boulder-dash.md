# Boulder Dash (U)

Boulder Dash (USA).nes

- MD5: d626996a16eaa69d15ec5afc9eb17cb6
- SHA1: 3aa63c41990e8d544ee79dd32701f51f09bb82ea
- SHA256: f3bb35eec2fed8b5153de951e58b3d201ca0eb2e376e2705dbb367d47aeeb754

## Secrets

No secret button code and no special password was found.

### Passwords for all levels

| Level | World 1 | World 2 | World 3 | World 4 | World 5 | World 6 |
|---|---|---|---|---|---|---|
| 1 | 000000 | 635870 | 840137 | 840967 | 225378 | 752053 |
| 2 | 423480 | 457397 | 432579 | 864111 | 995065 | 827100 |
| 3 | 532375 | 243481 | 606664 | 692551 | 724892 | 772974 |
| 4 | 724045 | 723846 | 231750 | 228733 | 923838 | 184904 |

1. Choose the number of players and press **Start**. Choose a colour with **Left** and **Right** and press **A**.
2. PASS WORD? appears. **Up** and **Down** change a digit, **Left** and **Right** move.
3. Press **A**.

These are the normal passwords that the game shows you. A wrong number starts at level 1 of world 1, the same as 000000.

Confirmed: tried in the emulator. All 24 were tried.

### Give up a stage

Useful when you are stuck.

1. During play hold **A + B** for a short time. The player dies and the world map comes back.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, PRG 32K, CHR 32K. NMI $A2C7, RESET $FF80 (-> $A000), IRQ $A2F3.

Status: **from code; giving up a stage was run in MesenCE.**

### Pad routine

`$A12B`. Both pads, read twice until equal. Held `$23`/`$24`, new `$29`/`$2A`; the current
player's copy is `$9A` (held) and `$9B` (new).
Bits are reversed: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no hidden button code

Every button check was followed; none is a sequence or a hidden combination. The title
(`$DA22`) reads only Left/Right/Select (players) and Start.

#### Passwords

The six-digit entry screen (`$A852`) compares with 24 fixed numbers at `$A921`. The game prints
the same table itself (`$AEFF`), so these are its normal passwords, not extra ones. There is no
additional entry with a special effect.

| Level | World 1 | World 2 | World 3 | World 4 | World 5 | World 6 |
|---|---|---|---|---|---|---|
| 1 | 000000 | 635870 | 840137 | 840967 | 225378 | 752053 |
| 2 | 423480 | 457397 | 432579 | 864111 | 995065 | 827100 |
| 3 | 532375 | 243481 | 606664 | 692551 | 724892 | 772974 |
| 4 | 724045 | 723846 | 231750 | 228733 | 923838 | 184904 |

(Row = `$74`, column = high half of `$75`.)

#### Give up a stage

Holding **A+B** during play counts up `$9D` (`$C07E`). At 64 passes (`$C389`) the player dies.
This is the way out when stuck, not a cheat.

Seen in MesenCE: the player dies and the world map comes back.

### Other button checks

| Where | Buttons | Purpose |
|---|---|---|
| $A65C | A/B/Select/Start | skip the first screen |
| $A6E7 | Left/Right, A | choose a value `$88` (0-15), a colour |
| $AB62, $AB9E | Start | leave the demo |
| $ABB3, $AC2A | Start | pause, resume |
| $AF31 | Up/Down, A | continue / end |
| $B6BD | directions, A | world map |
| $E017, $F0A1 | A/B, Start | leave story screens |

### Reset

`$FF80` -> `$A000`. The signature "SAS" at `$0176`-`$0178` keeps the high score over a Reset.
No press counter, no Reset trick.

Seen in MesenCE (26 December 2026): all 24 numbers were typed. Each gives its level in the low half of `$74` (0-3) and its world in `$75` ($00-$50), and the picture of that world comes. The made-up number 123456 gives `$74` = $80 and `$75` = $00, the same as 000000.
