# Seirei Gari (J)

Seirei Gari (Japan).nes

- MD5: c2cafa01ec4b5f8f4e9912fd075ddfe4
- SHA1: 4e12e3cca303f5c06509ead3c0b79a2117714371
- SHA256: 1b78813efd0993ea64877f5e6e0b80d29b88306c54c6603e4134644751b50c1c

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 16x16K PRG, no CHR ROM. NMI $CE29, RESET $C010, IRQ $CE9C.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The names and passwords, if the game has any, were not read for special words. Nothing was run.

Pad routine: the controllers are read at bank 15 $FE82. Buttons in `$034A`, `$034C`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The eight numbers at bank 15 $D664 are four points on a picture that must be chosen in the right order. It is a puzzle of the story.

New presses are in `$0349`. If `$0348` is set, controller 2 would be used instead of controller 1 ($FE61), but nothing that sets it was found. The other button tests are the menus, the pointer, the pause (Start) and the fights.
