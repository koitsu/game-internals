# The Jetsons - Cogswell's Caper (U)

Jetsons, The - Cogswell's Caper (USA).nes

- MD5: 3167180271c3606c054227e5035b2dff
- SHA1: 831d1d3359e6e25561de1f34c528d71459e9095d
- SHA256: e14b2d1492d757a7d5fa0770a4b2c5235e6a8cc3e91ba08aa67a3ceae179db27

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

Parts of a test mode of the makers are still in the game, but they cannot be used.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $C003, RESET $FFF0, IRQ $C006.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$00`/`$03` held, `$01`/`$04` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.

### Leftover

A part of flying with controller 2 is left at bank 5 $8248, but it can only write a 0 that is already there.
