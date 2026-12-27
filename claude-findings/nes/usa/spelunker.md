# Spelunker (U)

Spelunker (USA).nes

- MD5: 4ff59739cb14f70a0cf4fe69f7dbae90
- SHA1: 21c641914ab54a0a50792b6da77e7e51deafce36
- SHA256: 501b4f46fc7f63386d9b68c7a5071d0a7f3272fe1b4d62ebbc0de79a648927db

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A debug mode of the developers, with free movement, is left in the game. It is switched off, and no button can turn it on.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $84C6, RESET $8000, IRQ $8513

Status: **from code, not yet run.**

Pad routine: $B94C. Raw $FA/$FB, combined held $F2, previous $F4/$F5.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

### Leftover: a switched-off debug mode

At $86E6 the game reads the buttons and masks them with $00, so the test can never be true. The code behind it still tests Select ($20) in the previous reading and would switch $022B on and off. With $022B on, $86FF lets the player move freely and $9536 skips checks. The mask of 0 means no button on an unmodified cartridge can turn it on.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $847F | Start | pause |
