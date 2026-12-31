# Bad Dudes (U)

Bad Dudes (USA).nes

- MD5: 1c1e436fcd3d53408764a83d4b08f98c
- SHA1: 26e184e350f50bfa06038379a84f3b685b7509b8
- SHA256: 1286ed51643a4627e7b6f389be1d589827b94d626df569c7044e607b8eeacc3c

## Secrets

All three codes are entered on **controller 2**. For the two title codes: do not press anything except Select or Start on controller 1. If you pressed a wrong button, press **Reset** and try again. You can use both title codes together.

### 64 lives and 64 continues

1. On the title screen, where you choose one or two players, press **B, A, Down, Up, Down, Up** on controller 2.
2. Press **Start** on controller 1.

Confirmed: tried in the emulator.

### Double attack power

1. On the title screen press **Up, Up, Down, Down, Left, Right, Left, Right, A, B** on controller 2.
2. Press **Start** on controller 1.

Confirmed: tried in the emulator.

### Sound test after the ending

1. Finish the game and wait for the screen THE END.
2. Press **Right, Left, Down, Up, A, A, B** on controller 2. Do not press A or Start on controller 1 before that.
3. On controller 1, **B** plays the next of six sounds and **A** leaves.

Confirmed: tried in the emulator. (The screen was opened there by hand.)

### Leftover

A stage select on controller 2 is still in the game, but it cannot be used.

## Technical details

Mapper 4 (MMC3), PRG 8x16K, CHR 16x8K. NMI $CA73, RESET $FF30, IRQ $D015.
Bank 3's first 16K half runs at $A000, so its file addresses $8000-$9FFF are CPU $A000-$BFFF.
CPU addresses are used below.

Status: **from code; all three codes were run in MesenCE, the sound test from the title and not from the ending.**

Pad routine $CD27: held `$0221` / `$0222` (pad 1 / pad 2), previous `$0223` / `$0224`,
new presses collected in `$0225` / `$0226`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secrets: three button sequences on controller 2

$AE9D (bank 3) checks pad 2 against a stored sequence. Pointers at $AEE3, data at $AEE9:

| # | Data | Sequence on controller 2 | Where | Effect |
|---|---|---|---|---|
| 0 | `40 80 04 08 04 08` | B, A, Down, Up, Down, Up | title (1/2 player choice) | 64 lives, 64 continues |
| 2 | `08 08 04 04 02 01 02 01 80 40` | Up, Up, Down, Down, Left, Right, Left, Right, A, B | title | doubled attack power |
| 1 | `01 02 04 08 80 80 40` | Right, Left, Down, Up, A, A, B | THE END screen | sound test |

#### 64 lives ($A4CA-$A4D6)

Sets `$010A` = $40 instead of the default 3 ($A300). $C87F copies it to lives `$02BE` and continues
`$02BF`; each continue refills the lives from it ($C5A0).

#### Doubled attack power ($A50E-$A51A)

Sets `$0108` bit $08. Bank 4 $926C then doubles `$0418`, the power value looked up for the player's
attack; $9189 stores it for the enemy hit (`$0330,x`). Damage taken by the player uses a separate
path ($91D3) and is not doubled.

#### Sound test ($B607-$B65A)

Offered after the staff roll, once `$3B` = $0E ($B5FA). After the sequence, on controller 1:
B plays the next of six sounds ($22-$27, table $B65D), A leaves the test.
Outside the test, A or Start on controller 1 ends the screen and restarts the game.

#### Entering them

- Start on controller 1 begins the game. Both title codes can be entered on the same visit.
- There is no time limit, but a wrong button breaks the sequence.
- A wrong button that cannot begin either title code stays in `$0226` and blocks further attempts.
  Pressing anything except Select or Start on controller 1 blocks them too. Press Reset to clear it.
- The codes are cleared by Reset and when the game returns to the title. Continuing keeps them.

Seen in MesenCE: both title codes are accepted on the same visit. The game then begins with 64 lives and 64 continues instead of 3. A hit on the first
ninjas had power 2 with the attack code and 1 without it (`$0418` at $9189).

For the sound test I made the title jump to $B607 in the emulator's memory, instead of finishing the game. After the sequence, each B plays the next
sound and A leaves. Without the sequence B does nothing.

### Unused stage select

$A5AD counts A presses on controller 2 in `$0109`, and $C902 uses `$0109` as the starting stage.
Values of 7 or more go back to 0 ($A501). Nothing jumps to, calls or points to $A5AD, so a new game
always starts at stage 1. It looks like a stage select that was disconnected before release.

### Other input checks

- Intro $A37D, $A481: Select skips.
- Title: Select on pad 1 switches 1/2 players ($A4B8), Start confirms ($A4B1).
- Demo/story screen $A5DE: Select returns.
- Continue screen $AD64: Select switches, Start confirms.
- Character select $B78C-$B929: Left/Right and A.
- Pause $C25B / $C27F: Start.
- In play, `$0227` counts how long A is held, up to $2B frames ($CD8C). This is the charged attack.

### Reset

$FF30 clears RAM. No signature or press counter was found.
