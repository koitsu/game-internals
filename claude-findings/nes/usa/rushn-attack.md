# Rush'n Attack (U)

Rush'n Attack (USA).nes

- MD5: 3d8d171cfa55940d7f0ceff045cbe2f4
- SHA1: d9119cfb91c2980c542aff19600432119939cf0b
- SHA256: 5196bbc8a62e49853cdfba36bc23648fe25334faeb8dd0ec74a772424bf70777

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $C074, RESET $C008, IRQ $C0C2.
Status: **from code, not yet run.**

Pad routine: bank 7 $D0C2. New presses in $04/$05, held buttons in $06/$07.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

There is no button sequence like those in some other Konami games.

### Other checks

| Where | What |
|---|---|
| $D10D | Select and Start on the title |
| $C523, $F72A | Start or Select skips the demo and intro |
| $FB11 | Start pauses |

### Reset

$07F0-$07FF hold a signature (each byte equals its own low address, F0 to FF). If it is intact after Reset, the high score ($07E1) is kept. It unlocks nothing.
