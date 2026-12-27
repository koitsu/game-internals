# Wizards & Warriors III - Kuros - Visions of Power (U)

Wizards & Warriors III - Kuros...Visions of Power (USA).nes

- MD5: 3dea6167f644ee1de021cac056f5974a
- SHA1: 466a22fcfea022de948ea3713627b17db5911ec5
- SHA256: 4bea8890229ad384136b6c3f7b3a62b51a17c1f926597ce4894225dc8d11e35f

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

There are no special names for the high score table either.

## Technical details

Mapper 7, 16x16K PRG, CHR RAM. NMI $FFDC, RESET $FF75, IRQ $FEE7

Status: **from code, not yet run.**

Pad routine: bank 0 $B060. Held $04, new $05.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

The three letters entered for the high score ($0697) are only copied to the score table. They are never compared with anything, so there are no special names.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 0 $9075-$90D5 | D-pad, A | high score letters |
| bank 0 $9210 | Start | skips the opening screens |
| bank 0 $B691 | Select | in play |
| bank 1 $967D-$96F2 | D-pad | moves an arrow and changes amounts on a screen |
| bank 1 $A0C9 | Select | in play |
| bank 1 $A176 | Up | in play |
