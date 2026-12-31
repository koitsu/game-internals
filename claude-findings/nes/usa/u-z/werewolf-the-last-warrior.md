# Werewolf - The Last Warrior (U)

Werewolf - The Last Warrior (USA).nes

- MD5: 4551ac5fcf11bb9ab00f15982321a527
- SHA1: 185e031b75f4d082c7d17045db5921d7da9236cf
- SHA256: bf4314317d9ee46397e773be3ca196e0e3464afabcbddf3a5b30c6a7765fa83c

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C014, RESET $FF00, IRQ $C077

Status: **from code, not yet run.**

Pad routine: bank 7 $C106. Held $19/$1A, new $1F/$20.
Bits: A 01, B 02, Select 04, Start 08, Up 10, Down 20, Left 40, Right 80.

### Result: no secret codes found

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 6 $83D9 | Select, Up, Down, Start | title menu |
| bank 6 $84F8, $8C0C | Start | skips a screen |
| $DADF | Start | pause |
| bank 5 $9225 | Select | in play |
| bank 5 $A851-$BE32 | D-pad, A, B | moving and fighting |
