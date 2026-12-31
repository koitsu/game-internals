# Contra (J)

Contra (Japan).nes

- MD5: 72d6541992a722549c2dbef33b307fba
- SHA1: 0f9d205aefbce24c71e1772174520c8c2e91fe81
- SHA256: b5ed8649d847c66fed706205e3c1a614d3e629ca42a8e6b3cb228a0531113d2f

## Secrets

### 30 lives

1. On the title screen press **Up, Up, Down, Down, Left, Right, Left, Right, B, A**.
2. Press **Start**.

After a wrong button the code does not work until the title starts again. The game shows only four medals, but you have 29 lives in reserve.

Confirmed: tried in the emulator.

### Stage select

1. On the title screen hold **Up + Left + A + Select**.
2. Press **Start** and let go of Start only.
3. Keep the other four buttons held until the title has stopped flashing. (In the test they were held for eight seconds.)
4. The screen STAGE SELECT MODE appears. Choose with **Up** and **Down**, and press **Start**.

Confirmed: tried in the emulator.

### Sound test

1. Wait until the title has stopped scrolling.
2. Hold **A + B** and press **Start**.
3. On the screen SOUND MODE:
   - **Up** and **Down**: choose one of 43 sounds
   - **B**: play
   - **A**: stop
   - **Start**: back to the title

Confirmed: tried in the emulator.

### Message after the ending

1. Finish the game.
2. On controller 1 hold **Start + Select**, and nothing else, from the first moment of the staff roll until its very end. Do not let go even for a moment.
3. After the KONAMI logo a red text in Japanese appears. In short, Red Falcon mocks the foolish Earthlings: only the forward base on Earth is lost, and Red Falcon will never die.

Without the buttons the game simply starts over.

Confirmed in the emulator. The ending was reached there by changing the game's memory, not by playing to the end.

The American version ([contra.md](../../usa/a-e/contra.md)) has only the 30 lives; the other three secrets are not in it.

## Technical details

Mapper 23, 8x16K PRG, 16x8K CHR. NMI $F889, RESET $F80D, IRQ $F8E1.

Status: **from code; all four secrets were run in MesenCE.** The American version is in [contra.md](../../usa/a-e/contra.md).

Pad routine: $C1BD. `$F1` / `$F2` controllers 1 and 2 held, `$F5` / `$F6` new.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: 30 lives

On the title screen: **Up, Up, Down, Down, Left, Right, Left, Right, B, A**, then Start. $C193, table $C1B3; `$24` is the flag and $C2EB sets the lives. As in the American version, Select and Start do not disturb the code, and one wrong
button blocks it until the title starts again.

Seen in MesenCE: the first area starts with `$32` = 29 spare lives instead of 2. The display shows only four medals.

### Secret 2: stage select

On the title screen hold **Up + Left + A + Select**, press **Start**, let go of Start only, and keep the other four held until the title has finished flashing.

$C10E wants exactly those four buttons (`$F1` = $AA) as the game begins. A screen with the eight stages appears; Up and Down choose, Start begins. Not in the American version.

Seen in MesenCE: the screen is headed STAGE SELECT MODE and names the areas. Area 3, WATERFALL, was chosen and began. The four buttons were held for eight seconds after Start.

### Secret 3: sound test

When the title has stopped scrolling, hold **A + B** and press **Start** ($C23B).

| Button | Effect |
|---|---|
| Up, Down | choose one of 43 sounds |
| B | play |
| A | stop |
| Start | back to the title |

Not in the American version.

Seen in MesenCE: the list is headed SOUND MODE and begins with BGM 1. Start goes back to the title.

### Secret 4: message after the ending

Hold **Start + Select**, and nothing else, on controller 1 **all through the staff roll**, from its first moment to its end.

$83B2 in bank 4 checks this on every frame. If the buttons are ever not held, `$46` becomes $FF and the game simply starts over. If they are held to the end, $84AC shows an extra text in Japanese (bank 4 $855F). The code for this was not
found in the American version.

Seen in MesenCE: with the buttons held, a red text is written after the staff roll and the KONAMI logo. In short, Red Falcon mocks the foolish Earthlings: only the
forward base on Earth is lost, the next step is already taken, and Red Falcon will never die. Without the buttons nothing comes after the logo. To get to the ending
I set `$18` to 6 and `$19` to 0 by hand during area 1; the buttons were held from before the helicopter scene.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $CDAF, $CDCD | Start, Select | continue or end |
| $CE9E | Start | pause |
| $D320 | A | a player who is out takes a life from the partner |
| bank 5 $8001 | Start, Select | leave the demo |

### Reset

No button is read there. RAM is checked for old values only to keep the high score.
