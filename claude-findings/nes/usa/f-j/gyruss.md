# Gyruss (U)

Gyruss (USA).nes

- MD5: d22232a3971d4f866fae17fc837fad10
- SHA1: 5bdab5756dadc202f1dd09a829d004625bee37f9
- SHA256: 21d8cb04f68f148ef181c500db1c5faf788d2a91141ddc6b505aef9d41d3a918

## Secrets

### 30 ships

1. On the title screen press **Start** once, so that the choice of one or two players appears.
2. Press **A, B, Right, Left, Right, Left, Down, Down, Up, Up**. It is the famous Konami code backwards.
3. Press **Start**. The row of ships on the screen is full.

A wrong button does no harm; just go on with the right one.

Confirmed: tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8341, RESET $82D7.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: $8441. `$F5`/`$F6` new, `$F7`/`$F8` held.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: 30 ships

**On the title screen, when the choice of one or two players is shown, press A, B, Right, Left, Right, Left, Down, Down, Up, Up, then
Start.**

It is the famous Konami order played backwards. $8534 compares each press with the table at $8547 (80 40 01 02 01 02 04 04
08 08). After the last one `$20`, the number of ships, goes from 4 to 30.

- A wrong button does not send you back; the game just keeps waiting for the right one.
- The step counter `$4C` is not reset by the title screen itself.

Seen in MesenCE: `$20` goes from 4 to 30, and the row of ships on the screen is full. Without the code three spare ships are shown.
The choice of players appears after the first press of Start.

### Other checks

| Where | What it does |
|---|---|
| $84A3, $84C5 | Start or Select skips the opening |
| $850E | Title: Select chooses one or two players |
| $856A | Demo: Start or Select ends it |
| $9277 | Start pauses |

### Reset

RESET keeps the high score if `$03FC`-`$03FF` hold $FC-$FF, and sets the ships back to 4. No button check, no Reset counter.
