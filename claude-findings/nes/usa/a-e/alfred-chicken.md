# Alfred Chicken (U)

Alfred Chicken (USA).nes

- MD5: a3ebdac6daf7297c431f8468da953c41
- SHA1: a912e553b44ab419ba32c53d857a7e741fb59fff
- SHA256: d62cb263623797f36ef1ae992d816331a73f9c2f2d43f8a269d0b2dc2e2b8365

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 2 (UNROM), PRG 8x16K, CHR RAM. Fixed bank 7. NMI $C7E3, RESET $C5C6, IRQ $C84A.

Status: **from code, not yet run.**

Pad routine $8205 (bank 0): held `$12`, previous `$13`, new `$14`, released `$15`. Pad 1 only.
Bits (table $823D): A=01 B=02 Select=04 Start=08 Right=10 Left=20 Up=40 Down=80.

### Result: no secret codes found

- **Select is never tested** anywhere.
- New presses (`$14`) are only used for Start, or for "A, B or Start" to dismiss a screen.
- No code compares input with a stored sequence, and there is no input counter.
- There is no password screen, stage select or continue option.
- The level number `$93` is written in three places: 0 at new game ($C665), 5 after an event in
  bank 4 ($B7AF), and from door data ($F07E).

### Input checks

- Title: bank 0 $B6AB, Start only.
- Dismiss a screen (A/B/Start): bank 1 $BED9, bank 4 $BEB1, bank 6 $BE9B.
- Pause: $CD53, $CDBC, $CDD5, Start only.
- Movement, jumping, diving: $DC54-$DECB, $DF66, $E552, $E57D, $EACC-$ED17, bank 2 $B517,
  bank 6 $A3D6, $B84E, $BA04, $BA81.
- Doors: $EFEB, Up.
- Objects: bank 5 $8D9B / $8DD5 (Left/Right), bank 4 $BB8E (A held).

These in-play tests use held buttons and act on the current frame.

### Reset

Clears RAM ($8245) and sets the high score back to 1000 ($C629). Nothing survives, so there is no
Reset trick.
