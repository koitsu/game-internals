# Challenger (J)

Challenger (Japan).nes

- MD5: 365e2dff439f5250ad6e733031cedd9f
- SHA1: 05618355ac5c3094be3d072d0ef56ba74657a9b1
- SHA256: deaf33683f93a75a1f44846d96e6d8e2a1bc5d150196c3ba8b1188fe98712063

## Secrets

### Play along with the music

In one scene of the game (which one was not checked) press **A** or **B** exactly on certain notes of the tune, four times in all. Wrong presses do no harm. You get points, a thing appears next to you, and until the scene ends enemies that touch you are destroyed.

Not tried yet: this comes from reading the game's code. Nobody knows yet how hard this is by hand.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8004, RESET $8000, IRQ $8003.

Status: **from code.** Nothing was run.

Buttons: `$10` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$A843, called from the scene loop $A72F. A press counts when the music data at $FAA4 (position `$C3`) and $FB3C (position `$C4`) are $7C and $7A, or $1C and $0C. `$7D` counts to 4, then `$C0` = 1. While it is 1, $8DFC destroys the enemy instead of you.
