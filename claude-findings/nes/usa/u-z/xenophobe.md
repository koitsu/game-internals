# Xenophobe (U)

Xenophobe (USA).nes

- MD5: f214badb4bb288c2c359b433e1ea3e96
- SHA1: b91954e6fb5553c5db68d354ecd8f2308087739e
- SHA256: 397cc33da1e4a55933fea97a06baea0e6caa6f52dab5af2a24d8ed20d0835302

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8 x 16K PRG, bank 7 fixed at $C000. Status: **from code, not yet run.**

Buttons: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
`$0740/$0741` = held P1/P2, `$0742/$0743` = previous frame, `$0744/$0745` = copy for the player
being processed. New presses come from $C40F (P1), $C419 (P2) and $C405 (current player).

### Result: no joypad or Reset secret found

These are all the uses of the button variables in live code:

| Address | Use |
|---|---|
| bank 6 $8416 | title: Select picks 1 or 2 players, Start begins (either pad) |
| bank 6 $882A | second menu: Select steps through 3 choices (`$0795`), Start accepts |
| $C054 | Start pauses and unpauses (either pad). While paused, nothing but Start is read |
| $C575 | D-pad to one of 8 directions (`$0746`) |
| $CB91 | A |
| $DC51 | B |

No button sequence table, no held combination at power-on, no special use of pad 2.

**Reset:** $C000 always starts from scratch. No signature check and no Reset counter.

### Unused code

Banks 0-3 contain older copies of the menu code. Their calls into bank 7 are off by 10
bytes, so they could not work; they are leftovers.

### Not covered

Secrets that do not depend on buttons.
