# Muppet Adventure - Chaos at the Carnival (U)

Muppet Adventure - Chaos at the Carnival (USA).nes

- MD5: 82e3c83dabc9d3ae7f22f102afed6bf6
- SHA1: ac701fba31b4b7af56afb42c663978ef9b1f66aa
- SHA256: 919b1b243eef9a0e5aa3c375e7954255e2873a7b4b72dcb16a1158adfc391c61

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $D02A, RESET $FFE0, IRQ $D02A.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$09` pressed. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

`$02D3` at 3:$9320 is only the state of B in the last frame. Most other uses of the variable (36 of 43) were looked at: menus, pause and movement.
