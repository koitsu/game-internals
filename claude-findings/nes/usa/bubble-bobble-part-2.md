# Bubble Bobble Part 2 (U)

Bubble Bobble Part 2 (USA).nes

- MD5: 4d52954cd18127f0feda0bc23505b03a
- SHA1: 4b25c032f20282979386c9184a7477eee3e7cd3d
- SHA256: 9fded7f026adf964b8c1bb3d0fc0cf4976afc0a0d47b34e3c10a462ab52ef7ca

## Secrets

Both codes are for the ball-game bonus stages, which come after rounds 20, 40 and 60. Use controller 1.

### Let a friend play the opponent

Normally the computer plays the other side.

1. In the bonus stage press **Start** to pause.
2. Hold **Up** and press **A**.
3. Press **Start** to go on. The opponent now moves with controller 2.

Do the same again to switch it off. It ends with the bonus stage, so repeat it in the next one.

Confirmed: tried in the emulator in the bonus stage after round 20.

### Many balls at once

This works only in the bonus stage after round 60.

1. Press **Start** to pause.
2. Hold **Up** and press **B**.
3. Press **Start** to go on. The ball thrower keeps throwing; soon about ten balls are in the air.

Do the same again to switch it off.

Confirmed: tried in the emulator.

## Technical details

Mapper 4 (MMC3), 8x16K PRG, 16x8K CHR. NMI $E148, RESET $E000, IRQ $E132.

Status: **from code; both pause codes were run in MesenCE.**

### Controller reading

$E1E2-$E214, in NMI. Pad 1: held $0A, new presses $0E. Pad 2: held $0F, new presses $13.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secrets

Both are in the **ball-game bonus stages** and need the game **paused** first (Start). The code is at
$9B5E (16K bank 3, second half).

#### 1. Let a second person control the opponent: pause, hold Up, press A

- Toggles $A4. The same input turns it off again.
- With $A4 = 0 the opponent is played by the computer ($9D20).
- With $A4 = 1 the opponent's buttons are read from the other controller ($930A, table $932A). It
  becomes a two-player match.
- $A4 is cleared when each bonus game starts ($9267), so do it again each time.

Seen in MesenCE: in the bonus game after round 20 the opponent stops playing by itself and walks left and right with controller 2.

#### 2. Continuous balls: pause, hold Up, press B

- Toggles $AA. Only accepted in the third type of bonus game ($8F = 3).
- With $AA = 1 the ball thrower's timer $8E is restarted whenever it runs out ($97B8), so it keeps
  throwing balls.
- $AA is not cleared at the start of the bonus game.

Seen in MesenCE: in the bonus game after round 60 about ten balls are in the air soon after the code, and only one without it.

#### How to enter them

- Use controller 1. Press Start to pause, hold Up, tap A or B, press Start to resume.
- These do nothing while the game is not paused, and nothing in the pause of normal rounds.

#### Which bonus game

The bonus games come after rounds 20, 40 and 60 (bank 4 $9DFE and $9E07). For the tests I set the round number `$D8` to 20 and 60 in memory and ended
the round that way. The second type was not tried.

$D6 comes from the round number (table $9E14) and $92CC turns it into the game type:

| Rounds | Type |
|---|---|
| 1-40 | 1 |
| 41-60 | 2 |
| 61 and up | 3 (the only one that accepts Up + B) |

The round number is already raised by one when this table is read (bank 4 $9D61 and $8335 add 1 before $9DBC runs). So the bonus game after round 20 is type 1,
after round 40 type 2 and after round 60 type 3.

### Other checks

| Where | What |
|---|---|
| Bank 2 $A0A6, $A3FE, $A954 | Skip the intro screens |
| Bank 2 $A147, $A2A3 | Title: Select changes 1P/2P, Start begins. A test for Select+Start together at $A14D branches to the next instruction, so it does nothing |
| Bank 4 $BA58 | Pause in normal rounds, Start only |

No password and no other button combination found.

### Reset

RESET clears all RAM ($E099). No warm-start check.
