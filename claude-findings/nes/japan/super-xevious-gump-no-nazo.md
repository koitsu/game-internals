# Super Xevious - Gump no Nazo (J)

Super Xevious - Gump no Nazo (Japan).nes

- MD5: 1a1a70bbf7ce3725ca36cdb753217e5f
- SHA1: 6758bc7e8ae987bfa57bb45f3899f2d714073d2d
- SHA256: 6fff9e82a223330e68dfb631227d016d2ece2d237916ef10a592ba09a10379fb

## Secrets

### Stage passwords

1. Start a game. Do not shoot anything: the score must stay 0.
2. When the words SOLVALOU LEFT are gone, press **Start** at once. PAUSE appears. This must be in the first seven seconds of the game.
3. In the pause press **Up, Down, Left, Right, A, B** on controller 1, one at a time. Let go of each button before the next one.
4. The screen ENTER PASSWORD opens. Enter one of these numbers: **A** and **B** change a digit, **Left** and **Right** move.
5. Press **Start**.

| Password | Starts at stage |
|---|---|
| **6974** | 4 |
| **1797** | 7 |
| **5328** | 9 |
| **3580** | 11 |
| **6541** | 12 |
| **3024** | 18 |

The first stage is counted as 1. The game does not show the number. Any other number starts at the beginning. After a wrong button in step 3 the code does not work any more; press **Reset** and try again.

Confirmed: tried in the emulator. All six were tried. On the title screen the code does nothing.

## Technical details

Mapper 206, 8x16K PRG, 4x8K CHR. NMI $F912, RESET $F9D3, IRQ $F974.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 6 $A138. `$19` (1), `$1A` (2), old values `$1B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: stage passwords

In the pause at the very start of a game press **Up, Down, Left, Right, A, B** on controller 1, one at a time, letting go of each (bank 6 $A6E6, table $A711).
The check runs only in the pause: with bit 6 of `$5A` set the NMI calls $A717 ($F95B), which goes through $FE29 to $A6E6. $FE29 wants all score digits `$68`-`$6F` to be 0, and $A6E6 wants `$72` = 1, the first part of the first stage. `$64` counts the right presses.
The screen **ENTER PASSWORD** opens ($FCA7, text at $FDEA). Enter four digits: **A / B** change a digit, **Left / Right** move, **Start** confirms.

The game compares them with a list at bank 6 $A78B ($FDB8). The place in the list becomes the starting stage (`$72` = place x 8). Any number that is not in the list starts at the beginning.
The passwords in the list, with the value they give:

| Password | Place in the list | `$72` |
|---|---|---|
| 6974 | 3 | $18 |
| 1797 | 6 | $30 |
| 5328 | 8 | $40 |
| 3580 | 10 | $50 |
| 6541 | 11 | $58 |
| 3024 | 17 | $88 |

All other places hold 0000, which is the same as starting at the beginning. The first stage is place 0, so place 3 is the fourth stage.
One wrong button sets `$64` to $FF and blocks the code until Reset.

### Reset

RESET compares `$72` with $08 and `$59` with $90. No button is involved.

Seen in MesenCE (26 December 2026): the title code typed on the title screen did nothing; $A6E6 did not run in 6,000 frames of title and demo. In the pause after the start of a game (`$72` = 1, score 0) the six buttons set `$59` to $A0 and ENTER PASSWORD 0000 appeared. The six numbers gave `$72` = $19, $31, $41, $51, $59 and $89 soon after the start, one more than the values in the list, and six different landscapes. The made-up number 1234 gave the first stage. The first stage has `$72` = 1 for about 450 frames.
