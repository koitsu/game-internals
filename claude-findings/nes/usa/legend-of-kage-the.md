# Legend of Kage, The (U)

Legend of Kage, The (USA).nes

- MD5: a641833ef0cd0dd5acff4923d419752d
- SHA1: 657ff5d1aabc5b4a93828d9369079e9e36554c46
- SHA256: 42e590813c55ab6d5745fc525da6fa15535a3b7e93620eed1f6ae5bc73e807e4

## Secrets

### 10 lives

You need two controllers.

1. Hold exactly **A + B + Select + Start** on controller 1 and exactly **A + B** on controller 2.
2. Press **Reset** or switch the console on. Then let go.
3. While the title picture is still scrolling in, hold exactly **A** on controller 1 and exactly **B** on controller 2. It stops scrolling 4 to 6 seconds after the start.
4. Start the game. The screen shows 9 spare lives instead of 2.

Confirmed: tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $88F9, RESET $8000.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: $A3F7. `$0103` controller 1, `$0104` controller 2, `$0105` new.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: 10 lives

1. Hold exactly **A + B + Select + Start on controller 1** and exactly **A + B on controller 2**, and press Reset (or switch on).
   RESET reads the pads once ($8028) and sets `$0151` to 0.
2. Let go. While the **title picture is still scrolling in**, hold exactly **A on controller 1** and exactly **B on controller 2**
   ($8A9D).

The lives counter `$2B` becomes 10 (it starts at 3). Then start the game as usual. The second step no longer works once the title
has stopped scrolling.

Seen in MesenCE: the lives counter is 10 before the game and the screen shows 9 spare lives, against 2 without the code. The title stops scrolling 4 to 6 seconds after power-on.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| $80E5 | Select, Start | title |
| $8188 | Start | pause |

### Reset

RESET keeps the high score if four bytes at `$014D` are $AA. The only button check is the one above. No Reset counter.
