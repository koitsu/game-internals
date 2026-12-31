# Tom Sawyer no Bouken (J)

Tom Sawyer no Bouken (Japan).nes

- MD5: 514c21f764ef09ca501da06fe593572f
- SHA1: e5681af4479d6ef091ae9c8032b4a1259da39a8d
- SHA256: 6491c18742e3a456e36482b43b4b04bb9e815d018842097a42732107ea7c2e90

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

A list of buttons is left in the program, but the game never looks at it.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F8AD, RESET $F800, IRQ $4CD1.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$69` newly pressed, `$6B` held (controller 1), `$6A` and `$6C` the same for controller 2; pad routine bank 7 `$E091`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Controller 2 can steer when bit 6 of `$B7` is set.

A leftover: `$A181` in bank 6 compares the buttons with a list at `$A162` (08 04 04 01 ...). It is not in the table of states at `$A080`, and nothing calls it, so the list has no effect.
