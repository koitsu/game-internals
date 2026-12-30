# Dig Dug II - Trouble in Paradise (U)

Dig Dug II - Trouble in Paradise (USA).nes

- MD5: 36edfcb5b8e3b3710df95552613cd88b
- SHA1: 496ac44c6e58965f83583b748ee65783b3918915
- SHA256: dcd720295e5b597204b3913171d5df6a0f0243c8faf199dd57228f4e71879b54

## Secrets

### Choose any round

1. Go to the menu 1 PLAYER / 2 PLAYERS.
2. Press **A + Select + Start** together, all in exactly the same moment. Holding A first does not work. Try again if the game just starts.
3. Choose a round from 1 to 72 with **Up** and **Down**.
4. Press **A** or **B** to start.

Confirmed: tried in the emulator.

### Lives never run out

1. Start at **round 15** with the code above.
2. Score exactly **200** points with player 1.
3. Lose every life.
4. While the game over screen is shown, hold **A** on controller 1 and **B** on controller 2, and nothing else. Do not press Start or Select.
5. In the next game the word **HERANAI** ("does not go down") stands in place of the lives, and you never lose one.

It lasts until you press Reset or switch off.

Confirmed: tried in the emulator. (The score and the last life were set there by hand.)

## Technical details

Mapper 0 (NROM), 2x16K PRG, 8K CHR. NMI $A749, RESET $A52D, IRQ $A52D.

Status: **from code; the round select and the special game over were run in MesenCE.**

### Controller reading

$A8C1 (in NMI): pad 1 $2E (last frame $04FE), pad 2 $2F (last frame $05FF), current player $2D.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secrets

#### 1. Choose any round: A + Select + Start on the title menu

- $E93E: on the 1 PLAYER / 2 PLAYERS menu, if the buttons newly pressed in one frame are exactly
  A, Select and Start ($0D), $05F2 and $05F3 (highest round reached, one per player) become 71.
- The game then opens its normal round-select screen: **Up/Down choose round 1 to 72, A or B
  starts** ($E875-$E90F).
- All three must go down **in the same frame**. Holding A first does not work, because only new
  presses are compared.
- Without the code, the screen appears only after a game, and stops at the highest round you reached.

#### 2. Lives never run out: a special game over

At the game over screen ($E74C, called from $F2E8), all of this must be true:

| Check | Meaning |
|---|---|
| $0259 = $0E | You are on **round 15** |
| $04 = 2 and $05-$09 = 0 | Player 1's score is exactly **200** (the last two zeros are part of the screen) |
| $2E = $01 | Controller 1 holds **A** and nothing else |
| $2F = $02 | Controller 2 holds **B** and nothing else |

Then $05F4 is set. From the next game on:

- All three places that take away a life skip it ($BE20, $C6E6, $D0EC).
- The lives icons are replaced by the word **HERANAI** ($F62A, text at $F508), Japanese for
  "does not go down". That confirms what the code is for.
- It lasts until Reset or power off. Nothing else clears $05F4.

How to do it: use code 1 to start at round 15, score exactly 200, lose every life, and
hold A on controller 1 and B on controller 2 while the game over screen shows. Do not press Start or
Select, which leave that screen.

Seen in MesenCE: `$05F2` becomes 71. Three presses of Up choose round 4, and A begins there.

Also seen: after the special game over the next game shows HERANAI in place of the lives, and the count stays at 3 when Dig Dug dies.
Without it the lives run out and the game ends. Round 15 was chosen with code 1; the score of 200 and the last life were set by hand.

### Other checks

| Where | What |
|---|---|
| $A9EC | Start pauses (controller 1) |
| $E916 | Title: Start or Select opens the menu |
| $E9F4, $F2A6 | Start or Select leaves the demo and the game over screen |

Leftover code at $F69C-$F7xx lets controller 2 change values $05F9-$05FB and prints them on screen.
It looks like a developer test. Nothing in the ROM calls it, so it cannot be reached.

### Reset

$A54C compares $00-$03 with a signature. If it matches, the high score area ($04-$16) is
kept. The rest of RAM is cleared either way. No secret here.
