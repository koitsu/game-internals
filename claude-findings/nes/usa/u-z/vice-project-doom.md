# Vice - Project Doom (U)

Vice - Project Doom (USA).nes

- MD5: 34c954e49ba8e7f410fc3d76ad01ece0
- SHA1: 36b9dfa6fa60652ca0ad15e7a5c13192b62606bc
- SHA256: 4ce488710acc6ba9aba812c69ab7a7c2a08587f9fef95ec6e5a67b50792e2cf2

## Secrets

### Test mode: stage select and speed

1. Hold **A** on either controller while you switch the console on or press **Reset**. The screen shows nothing special.
2. From now on you can use **controller 2** at any time, also during a stage:

| Button on controller 2 | What it does |
|---|---|
| **A** | STAGE SELECT: **Up** and **Down** choose, **A** starts there |
| **B** | a number from 0 to 21, which includes the story scenes: **Up** and **Down** change it, **A** starts there |
| **Right** | slows the game down, one step for each press |
| **Left** | speeds it up again |

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E5A2, RESET $E39E, IRQ $E1DA

Status: **from code; the test mode and all four buttons were run in MesenCE.**

Pad routine: bank 7 $D6EC. Held $05/$06, new $07/$08.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: test mode

Hold **A** on either controller while you switch on the console or press **Reset**. Nothing shows on the screen, but test mode is now on. The check is $E3F1, right after the start-up code; it sets $93 to 1.

From then on, **controller 2** does this:

| Button on controller 2 | What it does |
|---|---|
| A | opens a screen headed **STAGE SELECT** (bank 1 $BEB7): Up and Down choose, A starts there |
| B | opens a bare number: Up and Down change it (0 to 21), A starts there ($E4E6). It includes the story scenes |
| Right | slows the game down, one step per press ($E53E) |
| Left | speeds it up again ($E545) |

These work at any time, also in the middle of a stage.

Start on controller 1 also gets a pause of its own in test mode ($E46E), used in the stages below number 18.

Seen in MesenCE:

- Holding A at power-on sets $93 to 1.
- STAGE SELECT shows entries such as 11 (stage 1-1, the driving stage) and 21A, which starts stage 2-1.
- On the number screen of button B, 03 starts a story scene.
- Pressing Right several times slows the game down, and a small number appears under the status bar (0F after four or more presses). Left
  brings the number down again (07 seen) and the game speeds up.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $CA90 | Select | changes weapon |
| $D37B | A | steps through four choices |
| $C5F0, $C669, $CE4D | D-pad, A, B | moving and fighting |
