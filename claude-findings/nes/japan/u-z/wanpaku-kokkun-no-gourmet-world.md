# Wanpaku Kokkun no Gourmet World (J)

Wanpaku Kokkun no Gourmet World (Japan).nes

- MD5: ece980ea03b0c1c2b0e83dd611a832a2
- SHA1: 66f413d2e95c096ab9aa43f9f0559e3be27c58bf
- SHA256: b5979d1142d52758aabf973fcd5f1666179e8be77ed353ef5339e5a5f0fa75a8

## Secrets

### Extra life on the pause screen

You get one more life, but only if all of this is true:

- You are on your **last life**: the number at LEFT is **0**.
- The number at TIME is exactly **50**.
- The **hundreds digit of your score is even** (0, 2, 4, 6 or 8). For example 200 is right and 300 is wrong.

1. Press **Start** at the moment TIME shows 50, so that the game is paused.
2. Hold **A + B**. LEFT changes from 0 to 1.
3. Press **Start** to go on.

You can do it again when you are back on your last life.

Confirmed: tried in the emulator. With a score of 300, with TIME at 49 and with LEFT at 1 nothing happened, as the code says. For the test the lives, the score and the time were set by hand.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FABA, RESET $FF70, IRQ $F26A.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 7 $F8A8. Buttons: `$08` new, `$0B` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Extra life

Bank 7 $F5AD, state `$19` = $0E (pause): `$0B` and #$C0 = $C0 (A + B held), `$D6` (lives) = 0, bit 0 of `$D9` (score in hundreds, low byte) = 0, `$DE` (time) = $32. Then $E5FB adds 1 to `$D6`, plays sound $1F and sets bit 4 of `$D5` to draw the number again.

| `$D6` | `$D9` | `$DE` | `$D6` after A + B |
|---|---|---|---|
| 0 | 2 | 50 | 1 |
| 0 | 3 | 50 | 0 |
| 0 | 2 | 49 | 0 |
| 1 | 2 | 50 | 1 |

### Leftover: a stage select

Bank 7 $F635-$F68A changes `$94` (0-6) and `$DF` (0-4) with Start, Select and the directions, probably to choose a stage. No jump to it was found.
