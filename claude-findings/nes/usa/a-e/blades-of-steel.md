# Blades of Steel (U)

Blades of Steel (USA).nes

- MD5: 87b367378643932e9e0fa6eb00a229c3
- SHA1: 26ab09e19d3f78d749443c116f29ffdd4186231d
- SHA256: 316e4c086802318e53857e25c26f9c86098ac0073e9a200e3618bf484e24bb24

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 2, PRG 8x16K, CHR RAM. NMI $C204, RESET $C1C5, IRQ $C266. Last bank fixed at $C000.

Status: **from code, not yet run.**

### Result: no secret codes found

Pad routine $C5E2/$C61C (called in NMI, read twice): new `$F5`/`$F6`, held `$F1`/`$F2` (pad 1 / pad 2).
In one-player modes (`$1D`=0) both pads are merged into pad 1.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

| Address | Check | Use |
|---|---|---|
| $C641 | Start, Select | title: Select changes the option (`$22`, 2 choices), Start confirms |
| bank 1 $87FF-$89DE | A/Start, B, Up, Down, Select | game setup: confirm, back, move |
| bank 1 $8BC9, $9D87, $A304 | A/Start, Start | skips result and break screens |
| $D5E3-$D5FC | Start | pause (`$25`) |
| bank 0 $ACFE | directions held, other buttons new | play, stored in `$042A,x` |
| bank 4 $A488 | all | play, stored in `$0650`/`$0652` |
| bank 1 $9612, $96F9 | A, B, directions | play |
| bank 1 $A685, $A6CA | Up, Down; A, B | small shooting game in a break |

No code compares input with a stored sequence, counts presses, or tests an unusual button combination.

### Reset

$C1C5 clears zero page, $0100-$01BF and $0200-$07DF. `$07E0-$07FF` is not cleared, but it holds only work values
(tournament data, and `$07FF`, which alternates between two break scenes). There is no warm-boot check, so Reset
has no hidden effect.
