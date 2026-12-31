# Geimos (J)

Geimos (Japan).nes

- MD5: 19866bb5103e3ee3d608f6df7ca44be3
- SHA1: 3dd24528516ee33af100fc76910bd4e14edb8665
- SHA256: f348e4cad5bb1432302fc6a9fd00be20893c932cb27f467d88d56798174519f4

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $B97D, RESET $B8D0, IRQ $61E3.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $BB12. Buttons in `$BE`, `$02`, `$BB`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen. $DBE0 plays the recorded buttons of the demo.
