# Honshougi - Naitou 9 Dan Shougi Hiden (J)

Honshougi - Naitou 9 Dan Shougi Hiden (Japan).nes

- MD5: a603888cc93a57cb9eb28533364ce208
- SHA1: 8e6304af20f3733627c346ddc7eda4b71ad148b6
- SHA256: 77370388d5851a3be8816d63d7fa285738e86e20e0d3e36e90348e5eb9e279e3

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C239, RESET $C000, IRQ $C000.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $FFE0. Buttons in `$DA`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
