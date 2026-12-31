# Life Force (U)

Life Force (USA).nes

- MD5: 3e138b2c1b0b71a17611edaf78c46095
- SHA1: 4fea1807ab79a4b69edca5a571cdf4318e14df62
- SHA256: c725a0c6b3eb52f542c10cf40538b69d0b163e5884ced7530dd250dbc02749b4

## Secrets

### 30 lives

1. On the title screen press **Up, Up, Down, Down, B, A**.
2. Start the game. The screen shows 29 spare lives.

- The longer Up, Up, Down, Down, Left, Right, Left, Right, B, A works too.
- With two players, both get 30 lives.
- You get 30 lives again when you continue.
- After a wrong button the code does not work until the title screen comes again.

Confirmed: tried in the emulator with one player. (For the continue, the lives were set to 0 there by hand.)

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $E76B, RESET $E70A.

Status: **from code; the title screen code and the continue were run in MesenCE.**

Pad routine: $EE2F. `$F1`/`$F2` held, `$F5`/`$F6` new.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: 30 lives

On the title screen, press **Up, Up, Down, Down, B, A**, then start the game.

The check is at $ED65, the list at $ED5A, the position in `$07EE`. After the sixth button `$07EF` becomes 1, and the lives are set to
30 instead of 3 ($EED0). With two players, both get 30.

- The game looks only at A, B, Up and Down here. Left, Right and Select are ignored, so the longer
  Up, Up, Down, Down, Left, Right, Left, Right, B, A works too.
- One wrong button (A, B, Up or Down) spoils it until the title screen is set up again.
- `$07EF` stays set, so you get 30 lives again when you continue.

Seen in MesenCE: the game begins with 29 spare lives on the screen. After a continue
there are 29 again; without the code a continue gives 2. (I set the lives to 0 by hand to get there.)

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| $EE78 | Select, Start | title: one or two players |
| $FD30 | Select, Start | continue screen |
| $FD89 | Start | pause |

### Reset

RESET looks for the numbers $F0 to $FF in `$07F0` to `$07FF`. If they are there, the high score is kept. No button check and no
Reset counter.
