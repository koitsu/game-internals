# Ikari Warriors (U) (PRG1)

Ikari Warriors (USA) (Rev 1).nes

- MD5: bd1fd579a6f45b625d86e5d1082792fa
- SHA1: 9d9b0e15caff17cb6997c4a3192845f08097a522
- SHA256: 142d300a2f9845bfa405ed3a1ebd474759452d0575bd37c5a55ec3385a5b4c29

Ikari Warriors (USA).nes

- MD5: c7a244ed038985c91a2091d53ab49714
- SHA1: 49b2fd54aa366477efa5a92b74de1b5bdb884a78
- SHA256: 5b7408a4168049bb4edc0f057e9c434342002397deaa328d6e9ec122af6fe5fd

## Secrets

### Continue, or join in

1. When you are out of the game, press **A, B, B, A** on your own controller. Let go of each button before the next.
2. You come back at the same place with 3 lives and a score of 0.

- No limit on how often was found.
- If nobody is alive any more, you have about 6.7 seconds. If your partner still plays, there is no time limit.
- After a wrong button start again.
- It does not work once the end of an area is reached.
- In a game for one player, **A, B, B, A** on controller 2 brings in the second player.

Confirmed: tried in the emulator. (The last life was set there by hand.)

### Choose the area

1. On the menu for one or two players, press these 32 buttons on controller 1:
   - **Up, Down, A, A, B, Left, Right, A**
   - **B, Up, A, Down, Right, Right, Left, B**
   - **Up, Left, A, Right, B, Left, Right, A**
   - **Left, Up, A, Down, A, Right, Left, B**
2. Press **Start**. The AREA screen opens.
3. **A** goes to the next area and **B** to the one before (1 to 4). **Start** begins.

- You have about 20 seconds. Press each button clearly and let go before the next, not too fast.
- After one wrong button, or one button too many, the code does not work until the title comes again.
- There is no sign that the code was right until you press Start.
- **Select** may be used in between to choose one or two players.
- High scores are not saved after this code.

Confirmed: tried in the emulator.

Both versions of the game have the same secrets.

## Technical details

Mapper 2 (UxROM), 8 x 16K PRG, CHR-RAM. Addresses are in the fixed bank (bank 7) unless noted.
Status: **from code; the area select and A B B A were run in MesenCE.** Joypad/Reset secrets only.

Buttons: `$43` / `$45` = held, P1 / P2 (`$C271`).
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
The game runs cooperative tasks; `$C32C` yields until the next tick (`$F4` = 4 frames in the
menus and in play).

### 1. Area select: 32-press code on the 1/2 player menu

Controller 1, then Start:

    Up    Down  A     A     B     Left  Right A
    B     Up    A     Down  Right Right Left  B
    Up    Left  A     Right B     Left  Right A
    Left  Up    A     Down  A     Right Left  B

| Address | Role |
|---|---|
| `$C512-$C536` | matcher, once per tick |
| `$C5CD-$C5EC` | table `08 04 80 80 40 02 01 80 / 40 08 80 04 01 01 02 40 / 08 02 80 01 40 02 01 80 / 02 08 80 04 80 01 02 40` |
| `$66` | presses matched; `$FF` = locked out |
| `$D000` | opens the AREA screen only if `$66` = `$20` (32) |

- Success gives no signal in this code. Press Start: an "AREA n" screen appears; **A** = next,
  **B** = previous (1-4, wraps), Start begins (`$D03A-$D078`).
- One wrong press locks it out until the title sequence restarts.
- An extra D-pad/A/B press after the 32nd also locks it out: there is no end check, and the byte
  after the table is `05`.
- Start and Select are masked off (`AND #$CF`), so Select can still choose 1 or 2 players.
- All buttons must be released between presses, and input is sampled every 4 frames, so each
  press and each gap must last at least 4 frames.
- The menu times out to the demo after 301 ticks (about 20 seconds), and input does not extend it.
- High scores: `$D551` skips the high score update unless `$66` is 0 or `$FF`. This blocks it
  after the code, and also after any correct partial entry (e.g. just Up, then Start).

Seen in MesenCE: after the 32 presses `$66` is 32, Start opens the AREA screen, A changes it to AREA 2 and the game begins there.

### 2. A B B A: continue, or join in

`$FF80`, table `80 40 40 80` at `$FFDD`. A player who is out presses **A, B, B, A** on their own
controller:
- score is cleared (`$FFC8`), lives reset to 3 (`$F61D`), and play resumes at the same place
- no limit on uses was found
- a wrong press only restarts the sequence; release all buttons between presses
- when nobody is alive, 100 ticks (about 6.7 seconds) remain before the game ends (`$D2AD`);
  if a partner is still playing there is no time limit
- disabled once the end of an area is reached (`$FB` set at `$D1F4`)

In a **1-player game**, player 2's task waits in the same routine from the start (`$F28D`), so
entering A B B A on **controller 2 joins the game**; `$FFD8` then sets 2-player mode.

Seen in MesenCE: after the last life (set by hand) A B B A brings the player back at the same place with 3 lives; without it GAME OVER
follows. On controller 2 it brings in the second player.

### 3. Nothing else hidden found

- The reset code skips clearing RAM if `$A5/$A6` = `AA 55`, but it writes `14 22` there and no
  direct store of `AA 55` exists. Looks like a leftover; Reset does nothing special.
- `$D000-$D008` compares `$66` with `$20` twice in a row; perhaps two different codes once existed.
- No sound test found. Other pad reads are menu, pause (Start on controller 1), and gameplay.
- Indirect accesses to the pad variables were not searched for.

### Version: PRG0

Same result: all 18 uses of the button variables are the same.
