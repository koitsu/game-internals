# Tennis (JU)

Tennis (Japan, USA) (En).nes

- MD5: 8d5178318901fe49d6724f43c883cc7e
- SHA1: 81f4d0bb5f0376afc14429893b4eae84f6ddcf89
- SHA256: ea41762cf027517d746544ec972a9369f86806ad2033ea987ea09991856d8b70

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read. Secrets that have nothing to do with buttons were not looked for.

## Technical details

Mapper 0, 1 x 16K PRG at $C000. Status: **from code, not yet run.**

Buttons: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
`$1A/$1C` = held P1/P2, `$1B/$1D` = same, but A and B only on the frame they are pressed.
During a match these are copied to the player objects ($CD0B) and read as `$C0`.

### Result: no joypad or Reset secret found

| Address | Use |
|---|---|
| $C119 | title: Start alone begins, Select alone changes 1 or 2 players |
| $C752 | level menu: Left/Right picks one of 5 levels, Start accepts |
| $C0B1 | Start pauses |
| $CD65-$CE49, $DBB8-$DBFE, $D5CB | D-pad moves and aims, A and B hit the ball |

No sequence table and no special use of pad 2.

**Reset:** RAM is cleared, except that the old frame counter `$27` becomes the first random number
at `$0500` ($C011-$C02B). This only makes the random numbers differ after a Reset. No Reset
counter.

### Not covered

Secrets that do not depend on buttons.
