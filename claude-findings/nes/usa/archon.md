# Archon (U)

Archon (USA).nes

- MD5: 5afa04adf845ae79f910701dab7c92d0
- SHA1: 71ada5b0b5959a82e02a0cd2b4a98f320bb793be
- SHA256: 2a74928fd61371dba5b0dc453cc53743b06be4c2d8da1367248e7bce75f1a825

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $FB12, RESET $C008, IRQ $FB12.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: $F916 returns the controller in `$2F`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
