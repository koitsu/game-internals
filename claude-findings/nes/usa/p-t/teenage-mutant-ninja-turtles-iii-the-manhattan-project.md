# Teenage Mutant Ninja Turtles III - The Manhattan Project (U)

Teenage Mutant Ninja Turtles III - The Manhattan Project (USA).nes

- MD5: 93103629a87a71053ac4b6709302c3d6
- SHA1: b415746db6f5165d88d61a25cdc18eeda0aaba48
- SHA256: 58631128884e7d5066c84eb2e1b9aa18d84c00ff562f8c38a6a0708a1a92b3da

## Secrets

### Option menu with stage select

1. On the title screen press **Up, Up, Down, Down, Left, Right, Left, Right, A, B** on controller 1. Note the end: **A first, then B**.
2. Start the game and choose your turtle. The OPTION menu opens.
3. Go to a line with **Up**, **Down** or **Select**, and change it with **Left** and **Right**:

| Line | What it changes |
|---|---|
| SCENE | where the game starts: BEACH, OCEAN, BATTLESHIP, BRIDGE and more |
| DIFFICULTY | EASY or NORMAL |
| PLAYERS | number of lives |
| SOUND | sound test: **A** plays, **B** stops |
| EXIT | begins the game |

Confirmed: tried in the emulator.

### Leftover

Three more codes are still in the game, among them the usual Konami code with B, A at the end. They do nothing in this version.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $F814, RESET $F7A8, IRQ $00E3

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: bank 15 $F8F0. New $F8/$F9 and $54/$55, held $FA/$FB and $56/$57.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: option menu

On the title screen, press on controller 1:

**Up, Up, Down, Down, Left, Right, Left, Right, A, B**

Note the order at the end: A first, then B. Then start the game, and an option menu opens first.

The check is bank 6 $862C (it runs at $A62C) with the list at $868A. It sets $2E to 1, and the menu at bank 9 $B7C5 appears whenever $2E is not 0. Select, Up and Down move between five lines:

| Line | Left and Right change |
|---|---|
| 1 | where the game starts, 0 to 14 ($58) |
| 2 | EASY or NORMAL |
| 3 | one of three settings for the number of turtles (lives) |
| 4 | sound test, 13 entries: A plays, B stops |
| 5 | leaves the menu |

Seen in MesenCE: the menu is headed OPTION and comes after the choice of a turtle. Its lines are SCENE, DIFFICULTY, PLAYERS, SOUND and EXIT.
SCENE begins with BEACH, OCEAN, BATTLESHIP and BRIDGE. PLAYERS is the number of lives; it went from 3 to 5. With BRIDGE the game began on the bridge.

### Leftover: three more codes for another version

The same routine has three more lists. They also need the ROM byte at $FFEF to be 1, and here it is 0, so they do nothing in this version. They would open other menus.

- Down, Down, Up, Up, Right, Left, Right, Left, A, B
- Up, Up, Down, Down, Left, Right, Left, Right, B, A
- A, B, Right, Left, Right, Left, Down, Down, Up, Up

The second is the classic Konami code, so here it does nothing.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $C06C, $C090 | Select, Start | title |
| $FE07 | Start | pause |
| bank 6 $833C-$8386 | D-pad, A | choice of turtle |
| bank 10 $BC82 | Select, Up, Down, A, Start | continue or end |
| bank 3 $AE37 onward | D-pad, A, B | moving and fighting |

### Japanese version

The Japanese version (`japan/p-t/teenage-mutant-ninja-turtles-2-the-manhattan-project.md`) has three other codes on the title and does not accept the one of this version.
