# Pocket Zaurus - Juu Ouken no Nazo (J)

Pocket Zaurus - Juu Ouken no Nazo (Japan).nes

- MD5: 160d6e1266728c2d2e9cc3693af134e1
- SHA1: 97f330772ebff916361e9fbb00d538caab1ea4a9
- SHA256: 784424ae2698e4481528a707b6875a203cffb60d55c2448e636ea5e455a32fcc

## Secrets

### Answers to the button riddles

At certain places the game shows the message アンゴウを ニュウリョクせよ！ ("Enter the code!") and waits for four buttons. This is a riddle that belongs to the game, not a cheat.

The answers, most likely one for each stage:

| Riddle | Press in this order | The hint that you get |
|---|---|---|
| 1 | **A, B, Left, Right** | The hero held up a holy sign on an evil peak. |
| 2 | **Left, Right, B, Down** | Put holy power on the back of the servant that seems to kneel, in the evil temple. |
| 3 | **A, A, Down, Left** | Climb the pillar of the hand that holds a sword, and set up that sword. |
| 4 | **B, Left, Up, A** | Shut in the evil servant that looks up at the sky, with the sword. |
| 5 | **Up, Down, A, Right** | The time for the fight has come. Stand at the door where the king of darkness comes out. |

One wrong button is enough to fail: you are thrown into another time and place.

Confirmed in the emulator: all five answers and one wrong one. (The riddle was started and its number was set there by hand. So it is not known at which place of the game each one is asked.)

### Other secrets

No other secret button code was found in the parts of the code that check the buttons.

## Technical details

Mapper 152, 8x16K PRG, 16x8K CHR. NMI $C828, RESET $C181, IRQ $C897.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $CB7B. new `$51`, held `$52`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Fixed answers inside the game

At certain places the game shows a message and waits for four buttons (bank 2 $A8BA, table $A8DE). Which row counts depends on `$36`, most likely the stage:

| `$36` | Bytes | Buttons | `$0534` (hint) |
|---|---|---|---|
| 0 | 01 02 40 80 | A, B, Left, Right | $4F |
| 1 | 40 80 02 20 | Left, Right, B, Down | $50 |
| 2 | 01 01 20 40 | A, A, Down, Left | $51 |
| 3 | 02 40 10 01 | B, Left, Up, A | $52 |
| 4 | 10 20 01 80 | Up, Down, A, Right | $60 |

`$B1` counts the right buttons; a wrong one makes it $FF. This is a riddle that belongs to the game, not a cheat.
An earlier version of this file had the buttons wrong, because it read the bits in the usual order.

Seen in MesenCE (26 December 2026): the riddle was started by hand (`$0301` = $11, `$0302` kept at $C3, `$03F2` kept at 0, two waiting times shortened) and `$36` was set to 0-4. Each right answer gave `$B1` = 4, `$0301` = $36 and the hint. A wrong last button gave `$B1` = $FF, `$0301` = $37 and the jump to another time.

### Result: no secret button codes

There is no other table of buttons.

### Reset

RESET compares `$59`/`$5A` with $41/$42 and `$37` with $0C. No button is involved.
