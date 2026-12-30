# The Adventures of Rocky and Bullwinkle and Friends (U)

Adventures of Rocky and Bullwinkle and Friends, The (USA).nes

- MD5: ae322fcf4102ed130c30c9a90faf652b
- SHA1: e663d58a89d57f360e97afd5b8544078a842c387
- SHA256: 972b6ecad458fa729d87faaf67961e5e56367db4b2921ed016bd585b82675c62

## Secrets

### Fly, never run out, and skip levels

1. During play stand still.
2. On **controller 2** press **B, A, A, Start, A, B, B, A**. Let go of each button before the next one.
3. A sound tells you that it worked.

From then on:

- You can fly: **Up** and **Down** on controller 1 move the hero straight up and down.
- Health, lives and bombs are always full.
- Controller 2 has new buttons:

| Controller 2 | What it does |
|---|---|
| **B** | go to the next of 11 levels or parts of levels |
| **A** | freeze the game as long as you hold it |
| **Start** | switch the cheat off |

After a wrong button just start the code again.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FE00, IRQ $C15D.

Status: **from code; the cheat was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $C654. `$041C` (pad 1), `$041D` (pad 2), `$041E` = both together.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: fly, never run out, and skip levels

During play, stand still and press on **controller 2**, letting go of each button:

**B, A, A, Start, A, B, B, A**

A sound confirms it. From then on:

- **You can fly.** Gravity is off, and Up and Down on controller 1 move the hero straight up and down.
- **Health, lives and bombs are filled up again in every frame** (`$0613` = $C0, `$0782` = 4, `$072E` = 10).
- Controller 2 has new buttons:

| Controller 2 | What it does |
|---|---|
| B | go to the next of 11 levels or parts of levels (table $BD5C) |
| A | freeze the game for as long as it is held |
| Start | switch the cheat off |

How it works:

- $BCA0 (bank 0) runs in every frame of play, but not in the demo (`$078E`), and only while the hero is not moving sideways (`$0693`/`$0694` = 0).
- The buttons are compared with the table at $BD72 (40 80 80 10 80 40 40 80). `$0791` counts the correct ones. A wrong button sets the count back to 0, so just start again.
- `$078F` = $FF switches the cheat on. The gravity routine at $D3F4 and the movement at $8650/$894B look at it.

Seen in MesenCE, in level 1: with the code Up lifts Bullwinkle off the ground, he stays there when it is let go, and Down lowers him. Health, lives and bombs that I had lowered by
hand were full again at once. B on controller 2 went to three new places in a row, A stopped all movement while held, and Start switched the cheat off. With the last button
wrong none of this happened.

### Leftover: a demo recorder

$8CBF records buttons for the demo.

### Reset

No reset trick.
