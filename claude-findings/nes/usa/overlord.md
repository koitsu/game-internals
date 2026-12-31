# Overlord (U)

Overlord (USA).nes

- MD5: 71a8f9413d9512f1d3e460694c138a23
- SHA1: 3b19633726dd83f7290cfb4c140249bbf69e1fbe
- SHA256: e531bb2f88870c328708decc2eb687ff064a44749208767bbf3bdab8363bccf9

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C5F3, RESET $FFB0, IRQ $FFDB.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$05` held, `$07` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

One oddity: Start together with Left on the title (bank 15 $F6F8) puts $7A instead of 3 in `$EF`, which goes to `$76CD`, the number of the message to show ($C121). Which message that is was not looked at, and it was not tried.
