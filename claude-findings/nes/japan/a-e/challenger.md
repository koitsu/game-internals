# Challenger (J)

Challenger (Japan).nes

- MD5: 365e2dff439f5250ad6e733031cedd9f
- SHA1: 05618355ac5c3094be3d072d0ef56ba74657a9b1
- SHA256: deaf33683f93a75a1f44846d96e6d8e2a1bc5d150196c3ba8b1188fe98712063

## Secrets

### Play along with the music

This works in scene 1, on the train (STOP THE EXPRESS!).

1. Stay alive for about 30 seconds without leaving the scene, until the tune comes to a short phrase that is played four times.
2. In each phrase there is one long note, a bit longer than half a second. Press **A** or **B** twice during that note.
3. Do not press A or B again until the same note in the next phrase. Press twice again.

You need four presses on the right notes with no wrong one between them. A wrong press sets the count back to nothing. Four very fast presses during one long note work too.

The word BONUS! appears next to you and you get 10000 points. Enemies that touch you are then destroyed (100 points each) and you live on, until the scene ends.

Confirmed in two parts in the emulator. The presses, BONUS! and the points were seen with a hero who was protected by hand until then. That an enemy no longer hurts you was seen in a second test, with the switch of the bonus set by hand. That it lasts until the end of the scene comes from reading the code.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8004, RESET $8000, IRQ $8003.

Status: **read in the code; confirmed in MesenCE, with help.**

Buttons: `$10` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$A843, called from the scene loop $A72F. A press counts when the music data at $FAA4 (position `$C3`) and $FB3C (position `$C4`) are $7C and $7A, or $1C and $0C. `$7D` counts to 4, then `$C0` = 1; any other press sets `$7D` to 0 ($A8B1). Holding the button counts once (`$7C`). While it is 1, $8DFC destroys the enemy instead of you, if its `$B4` is below $10.

### Emulator notes

The hero was kept alive by changing $8E0B from `clc` to `sec` in the emulator's memory; it was changed back after the bonus.

- $A843 runs in scene 1. The right moments, in frames after the start of the program: `$C3` = $4A at 2271-2283, $4C at 2295-2331 (the long note), $50 at 2349-2355, and the same again 192, 384 and 576 frames later. The whole tune repeats after 2880 frames. There are two more single moments of 6 frames each (`$C3` = $20).
- Two presses at `$C3` = $4C in two phrases: `$C0` = 1, BONUS!, score 10000. Four presses, one every 8 frames, in one long note: also `$C0` = 1. One every 12 frames is too slow.
- A press between the notes set `$7D` back to 0.
- After the bonus the hero lived for 2700 frames more without protection, but $8E06 (enemy destroyed) never ran.

Seen in MesenCE (31 December 2026): `$C0` = 1 set by hand, no protection, the hero stood still: an enemy touched him, $8DFC and $8E06 ran, the score rose by 100 and he lived on. With `$C0` = 0 $8E0B ran and he died.
