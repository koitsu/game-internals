# Wizardry - Proving Grounds of the Mad Overlord (U)

Wizardry - Proving Grounds of the Mad Overlord (USA).nes

- MD5: a3cea0820e7f8702190e8b98ed16dcf5
- SHA1: 0b28b297043db52a1eda106bba10754a2e4bfd75
- SHA256: fa6f807ebb790315375fb31ab0645767bd2d3e23fcff0cbed629f72b81efaf52

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C069, RESET $C003, IRQ $C1C9

Status: **from code, not yet run.**

Pad routine: bank 7 $C09E. Held $11, new $14.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

Every check is for one button, or for either of two buttons that do the same thing.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| bank 6 $80BA | Select, Up, Down | moves the arrow on the title |
| bank 6 $80CB, $8100 | A or Start | picks |
| bank 6 $84D1 | D-pad, A, B | menus |
