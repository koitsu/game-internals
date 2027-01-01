# The Bard's Tale II - The Destiny Knight (J)

Bard's Tale II, The - The Destiny Knight (Japan).nes

- MD5: ae8bd0c7392906c3a7aabb10c2c06141
- SHA1: e581d73d3c876400b6ea4da6ba22e87dc9de6b36
- SHA256: 170feb711cbb214cbbb6caf1d07fc1c8352c6f075cc8ef2bcddbf5d28589fa43

## Secrets

None found. All places where the game looks at the buttons were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C2DC, RESET $C000, IRQ $C000.

Status: **from code: all places that look at the buttons were read; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $D978. `$044C` = held buttons, `$044D` = those of the time before.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The number lists that the script found are spell and class numbers, not buttons. All button tests that were read ask for one button.

Read again on 31 December 2026: all 93 places with `$044C` are walking, menus, fights and the camp, each for one button. Controller 2 is not read. Reset ($C000) looks at no buttons and clears the work RAM.

Correction: this file had the order of the button bits the wrong way round. The pad routine puts the first button (A) into bit 0.
