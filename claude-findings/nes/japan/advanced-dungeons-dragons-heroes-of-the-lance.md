# Advanced Dungeons & Dragons - Heroes of the Lance (J)

Advanced Dungeons & Dragons - Heroes of the Lance (Japan).nes

- MD5: fccb08d728c0cf1c34cfdb7784ac66e6
- SHA1: 4c133667ea602a3fad6f402ef4c02f84fd1ae93c
- SHA256: 555175aae6a59340aeb878fe003be17328d930dc63e344070d55d1758f0b740b

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The game looks at **A** and **B** on controller 2 in a few places. What they do is not known.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C06B, RESET $C000, IRQ $C063.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C136. `$C5` (pad 1) / `$C7` (pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses. **A+Down** together ($DBAD) is a normal move of the hero.
Controller 2 is tested in a few places (A at $C61C and $DB63, A and B in bank 5 $98AB-$98D8). I did not work out what those tests are for.

### Reset

RESET checks `$03F4` for $40. No button is involved.
