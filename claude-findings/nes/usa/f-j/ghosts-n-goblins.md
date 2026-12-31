# Ghosts 'N Goblins (U)

Ghosts'n Goblins (USA).nes

- MD5: 80dcd911aaa221fd3de883d5128eb97c
- SHA1: 3430811ecc007fa469f5b74db277f872679266dd
- SHA256: a263db625853b563aca356a8651f69c9092428dd2b665b6fd5c75ea5b1439d31

## Secrets

### Stage select

Do this on the title screen with controller 1. Choose one or two players first. Press the buttons one at a time and let go of each.

1. Hold **Right** and press **B** three times. Let go of everything.
2. Press **Up**, then **B** three times.
3. Press **Left**, then **B** three times.
4. Press **Down**, then **B** three times.
5. Press **Start**.
6. On the map screen **A** goes to the next stage and **B** to the one before. **Start** begins.

Any other button after the code spoils it, also Select. After a mistake wait until the title screen starts again. In step 1 the A button works too.

Confirmed: tried in the emulator.

### Names of the makers after the ending

1. Finish the game and wait for the last page of the ending. It ends with "RETURN TO STARTING POINT. CHALLENGE AGAIN."
2. Within about 5 seconds press **A, B, Up, Down, A, B, Left, Right**, one at a time.
3. An extra page with the names of the makers appears for about 5 seconds.

Confirmed: tried in the emulator. (The ending was reached there by hand.)

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0F0, RESET $C008.

Status: **from code; the stage select and the staff credits were run in MesenCE.**

Pad routine: bank 7 $C278. `$42` held for controller 1, `$44` for controller 2.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
Both codes are for controller 1 and count correct presses in `$A7`; a wrong press sets it to $FF.

### Secret 1: stage select

**On the title screen:**

1. **Hold Right and press B three times** (A works too), then let go of everything.
2. **Up, B, B, B**
3. **Left, B, B, B**
4. **Down, B, B, B**
5. **Start**

Press the buttons one at a time and let go of each. On the map screen you can now choose the stage:
**A goes to the next stage, B to the one before** (14 of them, numbers 0 to 13), and Start begins.

- Steps 2 to 4 are compared with the table at $C61C: 08 40 40 40, 02 40 40 40, 04 40 40 40 ($C488).
  Step 1 is its own check ($C461).
- `$A7` ends at 15 ($0F). The map screen tests this at $D05F and changes `$AC`, the stage of the current player.
- Do not press Select after the code: any extra button spoils it. Choose one or two players first.
- A wrong button in steps 2 to 4 spoils the code until the title screen starts again.

Seen in MesenCE: after the code the stage name on the map screen changes with A, and the game begins at the chosen stage (`$AC` = 3 after three presses).

### Secret 2: staff credits after the ending

**On the last ending page, the one that ends with "RETURN TO STARTING POINT. CHALLENGE AGAIN.", press
A, B, Up, Down, A, B, Left, Right**, one at a time, letting go of each.

You have 300 frames, about 5 seconds, and the check is made when they are over (bank 1 $8721, table $87DD). Then an extra
page appears for another 300 frames:

```
PLANNING  HASSE AND FUJI
MUSIC     HAL AND WOOD
DESIGN    BLACK AND HASSE
PROGRAM   KAZZO
PRESENTED BY CAPCOM
```

Seen in MesenCE, with the end of the second round forced in memory: after the code this page appears before GAME OVER. Without it GAME OVER comes directly.

### Other checks

| Where | What it does |
|---|---|
| Bank 7 $C4A5 | Title: Select chooses one or two players |
| Bank 7 $C514 | Demo: Select or Start goes back to the title |
| Bank 7 $C58B | Continue menu: Select chooses, Start confirms |

### Reset

RESET compares `$8B`/`$8C` with $14/$22. If they match, `$8B`-`$FF` and the rest of memory are kept, so values such as
the high score survive. No button check, no Reset counter.
