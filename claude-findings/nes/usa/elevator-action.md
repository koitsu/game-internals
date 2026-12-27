# Elevator Action (U)

Elevator Action (USA).nes

- MD5: babe6cf38f81d545d3fb009e0c571188
- SHA1: 6d3ee9fa85a004d13008a1a124af4c3e1e332323
- SHA256: 9b07078689ab1ad6592882aaddb93325dab1db117c0c1aa5aaec8add9b6c1f79

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 0 (NROM), PRG 2x16K, CHR 8K. NMI `$8081`, RESET/IRQ `$8000`.

Status: **from code, not yet run.**

Pad routine `$81DD`: `$96` (pad 1) / `$98` (pad 2), with a copy in `$97` / `$99` that drops repeated A presses.
The active player's buttons go to `$0300` (`$BFD2`-`$BFFC`).
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

### Other checks

| Where | What |
|---|---|
| `$9D95`-`$9E09` | Title: Select picks 1 or 2 players, Start begins |
| `$9E44` | Start ends the demo |
| `$9ECE`, `$9F1A` | Start skips the title animation |
| `$C153`-`$C1C1` | Start pauses and resumes |
| `$DA78`-`$E617` | Reads of `$0300`: walking, jumping, ducking, shooting, elevators |

No code reads several buttons in sequence, and controller 2 is used only for player 2's turn.

### Reset

`$8019` looks for `8D AB` in `$06E3`-`$06E4`. If they are there, a Reset keeps RAM `$0300`-`$07FF`, which preserves things
like the high score. It counts nothing and unlocks nothing.
