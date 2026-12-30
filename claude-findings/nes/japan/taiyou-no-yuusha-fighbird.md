# Taiyou no Yuusha - Fighbird (J)

Taiyou no Yuusha - Fighbird (Japan).nes

- MD5: e3c46ffa56120249d68d54050b2f4ea8
- SHA1: cfed3f8bc2161acb786c008ebffa0303e653a7b6
- SHA256: deb4220c0888943a1e6647779ae9a5ba8069140ab9e18529e68347e91f930927

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FD69, RESET $FF00, IRQ $FD00.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D505. Buttons: `$19` new, `$18` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### What was read

- Bank 7 $EC7D: a screen with a number from 0 to 13, changed with Right and Left; Start uses that number, Select + Start leaves. It looks like a test screen. No jump to it was found, so it is probably a leftover that cannot be reached.
- Bank 7 $C028: tests for diagonal directions, part of the normal movement.
- Bank 3 $8A26: A or Start during a scene.
