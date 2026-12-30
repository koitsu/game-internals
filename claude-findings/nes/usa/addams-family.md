# The Addams Family (U)

Addams Family, The (USA).nes

- MD5: a3752af5836195222a99f1ae1f4931af
- SHA1: 1655f644f9480959ab6bef3d517a3627f985a9a0
- SHA256: 17ea2174f806bcfe077c56308559d9fe10b1e2c57c1a6b1e0f073e5ac0789bd6

## Secrets

### Infinite lives

1. On the title screen press **A, B, B, A, Left, Right, Left, Right**, one after the other. Let go of each button before the next one.
2. A small green "C" appears near the top left of the title screen. That means it worked.
3. Press **Start**. You never lose a life when you die.

You get only one try. After a wrong button press **Reset** or switch the console off and on.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $0104, RESET $C000, IRQ $0314.

Status: **from code; the title-screen code was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $CC23. `$045D` (held, pad 1).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: infinite lives

On the title screen press, one after the other, letting go of each:

**A, B, B, A, Left, Right, Left, Right**

You then never lose a life when you die. A small green "C" appears near the top left of the title screen when the code is right. Start then begins the game.

- $8DE2 (bank 2) compares each press with the table at $8E3A. `$0696` counts the correct ones; at 8, `$0695` = 3.
- `$0695` is drawn at PPU $2062: this is the mark.
- When Gomez dies, $E3D3 looks at `$0695`. If it is not 0, `dec $04ED` (lives) is skipped.
- **You get one try.** A wrong button sets `$0696` to $FF, and only the RAM clear at Reset or power-on undoes that.

Seen in MesenCE: with the code Gomez died again and again in the garden and still had 3 lives. With the last button wrong there was no "C", and the same walk went 3, 2, 1
lives and then to PRESS START TO CONTINUE.

### Other checks

| Where | Buttons | What they do |
|---|---|---|
| $8CE4 (bank 2), the scene with the gate of the house, after Start on the title screen | Start | goes on to the first hint page and the game. Not a secret: the scene does not end by itself |
| in play | Start | pause |

The program compares with Right+Start, but it adds Right itself to make Gomez walk ($89E0), so Start alone is enough. It works once he has walked in a little (`$12` at least $40).
Seen in MesenCE: without Start the scene was still there after more than two minutes.

### Leftover: a demo recorder

$B48E (bank 0) records the buttons for the demo that $B404 plays. Nothing reaches it.

### Reset

Clears the code. No reset trick.
