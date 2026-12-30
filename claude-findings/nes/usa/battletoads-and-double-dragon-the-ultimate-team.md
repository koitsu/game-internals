# Battletoads & Double Dragon - The Ultimate Team (U)

Battletoads-Double Dragon (USA).nes

- MD5: 1acb08be36de509b4a0d2337fd0de56d
- SHA1: 0218a66c6ee9887ec9115213a2f5b64055d79599
- SHA256: f45ca41c4636c982fa6d4b937efd4169024d8cb3f58d5740b0d13d865ad4a10c

## Secrets

All codes are for the **player select screen**, where you choose a Toad or a Dragon. For the first two:

- You can use either controller.
- Press the buttons one at a time, not slower than one per second, and not too fast (three per second worked well).
- Do it before anyone presses Start.
- After a mistake start again.

If you use one of them, the game restarts after level 7. (This comes from reading the game's code.)

### 10 lives and a level select

1. On the player select screen press **Down, Up, Up, Down, A, B, B, A**. A sound plays.
2. Choose your fighter and press **Start**. The red menu WARP ZONE - 10 LIVES opens.
3. Choose one of 14 levels, up to 7-1: **Right**, **Down** or **Select** goes forward, **Left** or **Up** goes back. **Start** begins.

Confirmed: tried in the emulator.

### 5 lives and a level select

1. On the player select screen press **B, A, Down, B, Up, Down**. A sound plays.
2. Choose your fighter and press **Start**. A blue menu opens. It has 12 levels, up to 5-2.

Confirmed: tried in the emulator.

### 5 lives only

1. On the player select screen hold **Up + A + B**.
2. Press **Start**. You get 5 lives instead of 3.

Each player can do this. It also works on the continue screen after you lose all your lives.

Confirmed: tried in the emulator.

## Technical details

Mapper 7 (AxROM), 16x16K PRG, CHR RAM. NMI $FF98, RESET $FFF2 (jumps to $8291), IRQ $FF72.

Status: **from code; the three codes were run in MesenCE; finishing level 7 was not.**

Addresses below are CPU addresses; the menu code is in 32K bank 6 (16K banks 12 and 13).

### Controller reading

$8DD2 (bank 0): pad 1 held $30, new presses $32; pad 2 held $31, new presses $33.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secrets

All of these are on the **player select screen** (where you choose a Toad or Dragon).

#### 1. Extra lives + level warp: Down, Up, Up, Down, A, B, B, A

- Checked by $9809 every frame, table $9879 (`04 08 08 04 80 40 40 80 00`).
- Sets $17 = 10 and plays sound $E2.
- You start with **10 lives** instead of 3 ($9888 takes the larger of 3 and $17).
- After the select screen the game goes to a "level" menu ($0682 = $0D) instead of straight to
  level 1. All **14** entries are open.

#### 2. Lesser version: B, A, Down, B, Up, Down

- Table $9872 (`40 80 04 40 08 04 00`). Sets $17 = 5 and plays sound $E0.
- **5 lives**, and the same level menu ($0682 = $0C) with the first **12** entries.

#### 3. Five lives: hold Up + A + B and press Start

- $9888: if the held buttons are exactly $D8 (Up, A, B, Start) when a player confirms with
  Start, that player gets **5 lives** instead of 3. No level menu.
- Each player can do it separately, and the continue screen uses the same routine ($E69C), so it
  should work there too.

#### Entering codes 1 and 2

- Either pad works: the check uses new presses from both pads together ($32 OR $33).
- At most 60 frames (1 second) between presses ($0749). A slow or wrong press starts over.
- One button per frame. Do it before anyone presses Start.
- Only one code can be active: the check stops once $17 is set.

Seen in MesenCE: the first code opens a red menu, WARP ZONE - 10 LIVES, and gives 10 lives; the second opens a blue one with 5 lives. Levels 7-1 and
5-2 start from there. Holding Up + A + B at Start gives 5 lives instead of 3. The display has room for only five hearts. Do not press too
fast: with 5 presses per second one was lost, with 3 per second all counted.

#### The level menu

$F363 handles it: Right, Down or Select goes forward, Left or Up goes back, Start confirms.
Labels come from $F5A4:

| Code | Entries |
|---|---|
| Both | 1-1, 1-2, 2-1, 2-2, 2-3, 3-1, 3-2, 3-3, 4-1, 4-2, 5-1, 5-2 |
| 10-life code only | also 6-1 and 7-1 |

#### Side effect at the end

When a level ends, $94F2 normally selects screen 4. If one of the two codes was used and level 7 has
just been finished, it selects screen 0 instead ($9504). Screen 0 is not a screen: bank 1 $9258
jumps to $FFF2, the Reset routine. **So with a code, the game restarts after level 7** instead of going on to the next
screen. Level 7 also gets an extra line of text ($90D6).

### Other checks

| Where | What |
|---|---|
| $83B9 | Start on either pad pauses |
| $9434 | Title menu: Select, Up, Down |
| $98BC | Player select: Left/Right/Select move, Start confirms |
| Bank 10 $9DA7 | Only keeps Start while the game controls the players |

### Reset

RESET clears all RAM and keeps no count or signature, so Reset does nothing special.

Seen in MesenCE (26 December 2026): the lives were kept at 0 by hand until the continue screen came. Up + A + B with Start there gave 5 lives (`$11` = 5), Start alone 3.
