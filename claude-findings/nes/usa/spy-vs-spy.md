# Spy vs Spy (U)

Spy vs Spy (USA).nes

- MD5: b1d503d517ec3775a6021b01f52e7378
- SHA1: aed01b736da4e955486434437dd6b6e928c64775
- SHA256: c5fb5d8afcddced549bda80259d7da7642f1ee13ddf324c567a77e9f740126f6

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8066, RESET $8000, IRQ $FFC7

Status: **from code, not yet run.**

Pad routine: $80A6, controllers in $09/$0A.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $D97C | any | leaves the first screen before its timer runs out |
| $E663 | one button at a time from the table $DBE3 | menus and pause |
| $E054 | D-pad, A, B | moves the two spies |
| $9AEC | any | leaves the end screen |
