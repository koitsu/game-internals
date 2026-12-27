# 2010 Street Fighter (J)

2010 Street Fighter (Japan).nes

- MD5: 1d59f7f167612eb492ea9f963db53523
- SHA1: d22580653cad9757dda09390b38b04736164a736
- SHA256: 1ffac510ce854c9c0ff3e00d525c3391a0715c3418f0ade7b40e53cc51459e75

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C275, RESET $FF80, IRQ $C3BD.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C18F. held `$10` (pad 1) / `$11` (pad 2), new `$12`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses. All tests are for one button at a time, or for directions. Start pauses the game (bank 6 $8080).

### Reset

No reset trick.
