# Mahjong RPG Dora Dora Dora (J)

Mahjong RPG Dora Dora Dora (Japan).nes

- MD5: f340ef581b149c62d73148147c2dc3e4
- SHA1: cfcaccfd23baaa76a31d0ee07378dba33d864cd6
- SHA256: f970a52d5db335ecc8f4c4f685ef7fd281c64e2684ef7ada2ef7a8d96fb940cd

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C04C, RESET $BFD0, IRQ $C0B4.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CA72. Buttons in `$04`, `$0500`, `$50`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen. 1:$8982 compares the exact place of the player together with Right or Up: these are doors.
