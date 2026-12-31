# Super C (U)

Super C (USA).nes

- MD5: 6cc6e1799a44f836b8183f7bb9143545
- SHA1: 032708cc9eb6e25d7ab43f50a3e572222f755239
- SHA256: d291f87376798251cc96828b91ec36c884594194cea1d90cee7f3c103f943a25

## Secrets

### 10 lives

1. On the title screen press **Right, Left, Down, Up, A, B** on controller 1.
2. Press **Start**. You have 10 lives instead of 3. The screen draws only four medals.

- You also get 10 lives when you continue and in later games, until Reset.
- After a wrong button the code does not work until the title starts again.
- Do not press Start or Select in the middle of the code while the title is still moving in.

Confirmed: tried in the emulator. (That it also works for continues and later games comes from reading the game's code.)

### Sound test

1. On the title menu hold **A + B** on controller 1 and press **Start**.
2. In the SOUND MODE **Up** and **Down** choose, **B** plays, **A** stops, **Start** leaves.

Confirmed: tried in the emulator.

### Take a life from your partner

1. In a game for two players, when you have no lives left, press **A**.

Confirmed: tried in the emulator. (The numbers of lives were set by hand.)

### Leftover

A stage select of the developers is still in the game, but it cannot be reached.

## Technical details

Mapper 4, PRG 8 x 16K, CHR 16 x 8K.

Status: **from code; both title screen codes and the unused stage select were run in MesenCE.**

Pad routine $FCFC/$FD33. Newly pressed: `$F1`/`$F5` (pad 1), `$F2`/`$F6` (pad 2). Held: `$F3`/`$F7`, `$F4`/`$F8`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: 10 lives

**On the title screen, pad 1: Right, Left, Down, Up, A, B. Then Start.**

- Checker: bank 0 $A29C, called every frame from the title scroll-in ($E3E8) and the menu ($E40B).
- Table $A2BD: `01 02 04 08 80 40 00`. Position is `$50`.
- Select and Start are masked out (`AND #$CF`), so Select can be used for the player count.
- Any wrong button, or two pressed on the same frame, sets `$50` = `$FF`: no more tries until
  the title restarts. Start or Select during the scroll-in redraws the title and clears `$50`,
  so enter the code before or after that, not across it.
- Success sets `$07EC` = 1.
- $E5A2: starting lives `$53` are 2, or 9 with the flag. Stage start adds 1 ($E845): 3 or **10**.
- The same routine runs on Continue ($EA4A), and nothing clears the flag except the reset code,
  so continues and later games also give 10 lives until Reset or power-off.

Seen in MesenCE: `$53` is 9 when the first stage begins, and 2 without the code. The screen draws only four medals.

### Secret 2: sound test

**On the title menu, hold A and B on pad 1 and press Start.**

- $E42F-$E446: on Start, if held `$F7 & $C0` = `$C0`, go to state 5 instead of starting the game.
- State 5 ($E4C9) runs the bank 2 screen at $9AD9.
- Up/Down picks the entry `$53` (0 to `$26`), B plays it, A stops the sound, Start leaves.
- The last entry (`$26`) has no single sound number. It starts a scripted sequence of sounds
  from the table at $9F62.

Seen in MesenCE: the list is headed SOUND MODE and begins with BGM1. Start goes back to the title.

### Reset

$FB0E: `$07EA/$07EB` = `53 B1` marks a warm start and keeps only `$07E0-$07E2` (high score).
Everything from `$07E3` up is cleared, including the 10-lives flag. No Reset counter.

### Unused code: stage select

Bank 0 $A2C4 is a finished stage select. Up/Down changes the area `$50` (0-7), the number blinks,
Start begins there. It is called only from $E4BF, which needs sub-state `$19` to be 2 or more
in state 2. That state starts at 0, goes to 1, then starts the game and moves on, so **no input reaches it**.

Seen in MesenCE with `$19` held at 2 by hand: "AREA 1 PLAY SELECT" appears on the title with a blinking number. With area 2 chosen, Start begins
area 2.

### Not covered

A player with no lives left can press A to take one from the other player ($8478). That is an ordinary game feature.

Seen in MesenCE (26 December 2026): game for two players. Player 1 had `$53` = 0 and player 2 `$54` = 5, set by hand; both then lost lives in the normal way. When GAME OVER stood on the side of player 1, A on controller 1 brought him back and `$54` went from 4 to 3. The partner needs at least one life to spare ($8485).
