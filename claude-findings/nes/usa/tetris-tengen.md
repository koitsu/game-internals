# Tetris (Tengen)

Tetris (USA) (Tengen) (Unl).nes

- MD5: 2aa73cc1b57a42a61e5cb3e84908064d
- SHA1: ae18422396bad1619153f1b156688399a2022a61
- SHA256: 53970a2b25819f9514bb7f32a7b568a3f4bdbd8754da9e7b9142020f1ab8ea62

## Secrets

Press **Start** to pause, enter a code, then press **Start** again. Each player uses their own controller. Press one button at a time. After a wrong button start the code again.

### Go up one level

1. In the pause press **Up, Down, Up, Down, Left, Right, B, B, A**.

You can repeat it. The level stops at 17.

Confirmed: tried in the emulator.

### Get a long bar

1. In the pause press **Down, Down, Left, Right, Left, Right, B, A**. The piece that is falling becomes a long bar.

It works once in each level.

Confirmed: tried in the emulator.

### Take back the last piece

1. In the pause press **Left, Down, Right, Up, Left, Down, Right, B, A**. The piece that landed last comes back at the top.

It works once in each game.

Confirmed: tried in the emulator.

(How often each code works comes from reading the game's code.)

## Technical details

Mapper 148, 2x16K PRG, 2x8K CHR. NMI $A7AC, RESET $A911, IRQ $A911

Status: **from code; the pause codes were run in MesenCE.**

Pad routine: $A400. Held $42/$43, new $46/$47.
Bits: A 01, B 02, Select 04, Start 08, Up 10, Down 20, Left 40, Right 80.

### Secret: three codes while paused

Press Start to pause, enter a code, then press Start again. Each player uses their own controller.

| Code | Effect |
|---|---|
| **Up, Down, Up, Down, Left, Right, B, B, A** | goes up one level |
| **Down, Down, Left, Right, Left, Right, B, A** | the current piece becomes a long bar |
| **Left, Down, Right, Up, Left, Down, Right, B, A** | takes back the last piece |

The code is $B4A9, called from the pause loop at $B5C5. The lists are at $B5A8, $B5B2 and $B5BB. Each press must be a single button, and a wrong one starts the code over.

- **Level up**, $B4DB: adds 1 to the level, which stops at 17. It can be repeated. In the mode where two players work together, both get it.
- **Long bar**, $B52B: puts piece 1 at the top of the well. Its shape at $86CB is four blocks in a row. It works once, and again after each new level ($959C).
- **Take back**, $B559: the game keeps a copy of the piece, its place and the score each time a piece lands ($85B3). The code brings those back, and the current piece becomes the next one. It works once per game.

Seen in MesenCE: the level goes from 0 to 1, and to 2 when the code is entered again in the next pause. The falling piece turns into a long bar. The third code took a landed piece
off the floor and gave it back at the top.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $82F3 | A + B | joins in or plays again after a game |
| $B5D4 | Start | pause |
| $9FA0-$A02F | Select, Start, Up, Down | menus |
| $9C0B | Up or Down on both controllers | moves some text on an intro screen by up to 8 dots |

The last one looks like a tool for lining up the picture. It needs the same button on both controllers.
