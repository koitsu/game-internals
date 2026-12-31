# T&C Surf Design (U)

Town & Country Surf Designs - Wood & Water Rage (USA).nes

- MD5: 9a90ff38a781465f31958b45e83f52e2
- SHA1: 2cc87d2496728e225849c4d01c8b8c7301bf2e89
- SHA256: 6b63a96d5dc898544eea9fd8db637b60dd666f35158b14fb7293be9ac02738f8

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 3, 2 x 16K PRG. Status: **from code, not yet run.**

Buttons: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
`$0703` = held buttons of the player whose turn it is ($8658 picks pad 1 or pad 2).

### Result: no joypad or Reset secret found

| Address | Use |
|---|---|
| $8251 | title: Start |
| $8295 | menu: Select steps through 6 choices, Start accepts |
| $FDA8 | character choice: A or B |
| $C7D8 | Start pauses; nothing else is read while paused |
| $932B-$9E72 (first bank) | skateboarding: D-pad, A, B |
| $BBA9, $C115-$C556 | surfing: D-pad, A, B |

The skateboard code counts repeated B presses ($9B06) to build up speed. That is a normal
control, not a hidden one. No sequence table was found.

**Reset:** $8001 clears RAM. No signature check and no Reset counter.

### Not covered

Secrets that do not depend on buttons.
