# Kero Kero Keroppi no Daibouken (J)

Kero Kero Keroppi no Daibouken (Japan).nes

- MD5: 5b4ad5163d43facfbf3b350295de7b3c
- SHA1: 6a4c9e5e79e0cbc117b7d49e2e02bc4cd9dc3d7e
- SHA256: d1616dcae57759058fd8dde39d07433d446fca1d00aa04a817f9347711e0a13b

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $A2A5, RESET $A96B, IRQ $AA8C.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 0 $A32B. Buttons in `$6A`, `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The seven codes at bank 1 $C817 have six digits (0, 1 or 2; the first is 000202) and are the ordinary passwords of the stages.

The other button tests are the menus, the pause (Start), walking and jumping. The list of passwords has only these seven codes.
