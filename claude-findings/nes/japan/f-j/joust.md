# Joust (J)

Joust (Japan).nes

- MD5: 3277be6bf20087e2dc60f3a65fc8c8f3
- SHA1: 3f58d5a3967dd5f144db11bc9e9ab9328c0197be
- SHA256: 10251fdeafa409d0c5d88a886d82745fb60b456fda5d2a592bf337bf05c69b20

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C065, RESET $C000, IRQ $C174.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C165, bank 0 $D086. Buttons in `$00`, `$01`, `$0200`, `$0201`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
