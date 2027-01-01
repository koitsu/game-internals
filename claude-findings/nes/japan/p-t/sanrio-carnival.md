# Sanrio Carnival (J)

Sanrio Carnival (Japan).nes

- MD5: e04532cc64ba5f9803e1398fee3603dd
- SHA1: 9ed2bb97085a284721f4bbf33ffebdc225c9a700
- SHA256: 970720f1e0126d3ce41a71ff1a391855ae3dc74b78947ec83c6a2d5cea2a5a38

## Secrets

You need two controllers for both secrets.

### Stages 7 to 12

1. In the menu choose the third line, ステージをクリア (clear the stage).
2. On the next screen (BLOCK and BGM) hold **A + B** on controller 2 and press **A** or **Start** on controller 1.
3. The list now shows the stages 7 to 12 instead of 1 to 6.

Confirmed: tried in the emulator. Stage 7 began.

### The hidden PUZZLE game

1. In the menu choose the second line, めざせハイスコア (aim for the high score).
2. On the next screen (BLOCK and BGM) hold **A + B** on controller 2 and press **A** or **Start** on controller 1.
3. The list has a fifth line: PUZZLE, ブロックの らっかの ない ゲームです (a game in which the blocks do not fall). Go down to it and press **A**.

It begins at level 6 with 30000 points. The pairs still come down as usual, but by the code the blocks that hang in the air after a line was removed stay where they are.

Confirmed: tried in the emulator up to the start of the game. That the blocks stay in the air comes from reading the code.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $C0BB, RESET $C000, IRQ $C000.

Status: **read in the code; confirmed in MesenCE.**

One byte for each button: `$40` and `$43` new Start and A on controller 1; `$024E` and `$024F` held A and B on controller 2.

### The two switches

- Bank 1 `$CA82`: when A or Start is pressed (`$43`, `$40`) and `$024E` and `$024F` (A and B on controller 2) are both held, `$0238` = 1; only if `$26` and `$79` are 0 (`$26` is the line of the main menu: 3, 2, 0, 1 from top to bottom). `$CB5B` then shows text `$72` and sets `$02D0`, the first stage of the list, to 6.
- Bank 1 `$CDEA`: the same buttons, `$0235` = 1. It is tested at `$CE42` (the list with the fifth line), at `$DD51` (skips the search for blocks without support, `$16` = `$0E` at once instead of `$0D`) and at `$EC1F` (skips counters). Line 5 uses the level and points of line 2 (`$EC36`).

### Seen in MesenCE

Seen in MesenCE (31 December 2026): with A + B held on controller 2, `$0238` = 1, `$02D0` = 6 and STAGE 07; `$0235` = 1 and the line PUZZLE. Without controller 2 both stayed 0, with the stages 1 to 6 and four lines. In the game for two players the buttons did nothing.

[Sanrio Carnival 2](sanrio-carnival-2.md) has no such test: its program was searched for the same variables, and its own list of button tests shows nothing like it.
