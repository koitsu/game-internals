# Ninja Jajamaru Kun (J)

Ninja Jajamaru-kun (Japan).nes

- MD5: 3f12956ecc46e43caf415abcd7af0eab
- SHA1: 8cc58c63f19c6f213bfb2bcd5900104f6106fe35
- SHA256: c923fd57992d8d21df07315344f7ac025bb56229786519aab9ea35f89bcaa4de

## Secrets

### Win the bonus stage with Select

1. Collect 3 of the items that bring you to the BONUS STAGE and finish the stage.
2. In the BONUS STAGE press **Select**.

The stage ends within about a second and counts as won, as if you had hit every target. You do not get the points for targets you did not hit. In normal stages Select does nothing.

Confirmed: tried in the emulator.

## Technical details

Mapper 87, 1x16K PRG, 2x8K CHR. NMI $8003, RESET $812F, IRQ $80AD.

Status: **from code, not yet run.**

Read again for this ROM: 2 bytes differ from the dump used before ($DDA8 and $DDF3, the length of two jumps in the code
that keeps an object inside the stage). They have nothing to do with buttons and change nothing you can see.

Pad routine: the controllers are read at $C916. `$96`/`$97` hold the buttons, `$98` the ones before.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: win the bonus stage with Select

**In the BONUS STAGE press Select. The stage ends within about a second and counts as won,** as if you had hit every target.

- The main loop of the bonus stage ($C3E8) calls $8CD6. This checks for Select and sets `$28` and `$29` to 0. `$28` has one bit for each target that is left.
- $8CF2 looks at `$28` every 64 frames. When it is 0, `$20` becomes $81, the value for a win. When the time runs out it becomes $80.
- After a win you see the winning scene ($8822), and the next bonus stage has one more target, up to 4 (`$2D`).
- You do not get the points for the targets you did not hit.
- Normal stages call the same routine 12 bytes later ($8CE2), after the check, so Select does nothing there. It looks like a test function that was left in.

The bonus stage comes after a normal stage once you have collected 3 of the items that count up `$26` ($E516, $C2B3).

### Other checks

| Where | What it does |
|---|---|
| $ECE9 | Title: Select chooses the players, Start begins |
| $ED65 | Start pauses |

### To test

To test: in the BONUS STAGE press Select once: `$28` = `$29` = 0 at once, and `$20` = $81 within 64 frames.

Seen in MesenCE (26 December 2026): the first stage was ended by hand (`$28` = `$29` = 0) with `$26` = 3, and the BONUS STAGE came. Select there: `$28` = `$29` = 0 at once, then `$20` = $81, and the winning scene with hearts. The same without Select: `$20` = $80 and the scene for a loss.
