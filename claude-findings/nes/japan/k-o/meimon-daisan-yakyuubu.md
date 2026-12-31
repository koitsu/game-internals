# Meimon! Daisan Yakyuubu (J)

Meimon! Daisan Yakyuubu (Japan).nes

- MD5: 7b80643b9d08de4f924c21aabefc5860
- SHA1: fc1c79436db5dc28436821057dbb2bf6fffa61cb
- SHA256: f9bea8b10ad022ea1160359954a3736774bc3f063e19f7aec5ba7eadf97de632

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 16, 8x16K PRG, 16x8K CHR. NMI $FB15, RESET $F9E2, IRQ $FE65.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C29A. Buttons in `$0415`, `$1B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

`$0415` is copied to `$0419` for the side that is on turn. $D020 (A or B in the field) and the menus are ordinary.
