# Gambler Jiko Chuushinha (J)

Gambler Jiko Chuushinha (Japan).nes

- MD5: e3b91b69ad30eaf0d8d2958e2d0ab24a
- SHA1: 72c32b36e0a96692bf9a80981e2d9b048ab510a2
- SHA256: 2b1e0b8b8268e2edfde9c94eb2572f55c9d7c4170d540cda5bb717fc64296571

## Secrets

### Code when choosing the opponents

1. On the screen where you choose the opponents (first mode) press on **controller 2**: **Up + B, Up, Right + B, Down, Right, Up, A + B, Left**. The two buttons of a pair must go down at the same moment.
2. A sound tells you that it worked. One of the characters can then probably be chosen again and again.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $F009, RESET $FFD9, IRQ $F06C.

Status: **from code.** Nothing was run.

Buttons: `$D1`/`$D2` held, `$D4`/`$D5` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 14 $9EDE compares the new buttons of controller 2 (`$D4`) with the list at $A4FC: 12 10 82 20 80 10 03 40. A full match sets `$E4` to 0. $9777 and $99B2 then keep character $13 on the board. On some bank screens the d-pad of controller 2 moves sprites a little (bank 1 $8041).
