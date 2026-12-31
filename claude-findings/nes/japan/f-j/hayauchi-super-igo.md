# Hayauchi Super Igo (J)

Hayauchi Super Igo (Japan).nes

- MD5: 7d97f4a4b23eaa93369350b954d1a37d
- SHA1: 7f2cbc38f055cde714c3c6ee585de7050a040ca8
- SHA256: 17caddeeecde4f4970fa6f02b39fbb509a28f868dad3dab3535491996606c8f8

Hayauchi Super Igo (Japan) (Rev 1).nes

- MD5: 15a9cfc074302a4994c0800d0e87ab49
- SHA1: 5ba75f7d30b0ea81a45cd6bdd4d2ff49a9b91d0b
- SHA256: 57fd3246b21556cd4a5a79f67c50ed25c5ca1a2a7a1f89f164938c7ff1b7641d

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $FEFA, RESET $FED0, IRQ $FF9F.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 0 $8054. `$26`, `$27`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.

### Reset

RESET checks `$C2` for $FF. No button is involved.
