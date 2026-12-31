# The Bard's Tale II - The Destiny Knight (J)

Bard's Tale II, The - The Destiny Knight (Japan).nes

- MD5: ae8bd0c7392906c3a7aabb10c2c06141
- SHA1: e581d73d3c876400b6ea4da6ba22e87dc9de6b36
- SHA256: 170feb711cbb214cbbb6caf1d07fc1c8352c6f075cc8ef2bcddbf5d28589fa43

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C2DC, RESET $C000, IRQ $C000.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $D978. Buttons in `$044C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The number lists that the script found are spell and class numbers, not buttons. All button tests that were read ask for one button.
