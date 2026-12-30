# Wario no Mori (J)

Wario no Mori (Japan) (En).nes

- MD5: 9cb1fea6196065420ce7c8e71ef0cb1a
- SHA1: ee2414406224732f5d09cc62ec721753fbe87b88
- SHA256: 472bf121ee28f06c1205a8f290900bae26cb6beb4292ae140b8a6078a16ec1df

## Secrets

### Back to the title

1. Hold **Select + Start**. The game stops and you are back at the GAME MODE menu.

Confirmed: tried in the emulator.

### Leftover

Two tools of the developers are still in the game, but nothing opens them.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $C6BC, RESET $FFB0, IRQ $C710.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 15 $CC96. `$4F` new, `$4B` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Wario's Woods.

### Secret: back to the title

**Hold Select+Start** (bank 0 $82CC). The game starts again.

### Leftover

Bank 0 $82EC and the demo recorder at bank 2 $BA67 are still there, as in the American version. Nothing calls them.

Seen in MesenCE (26 December 2026): the buttons lead to the GAME MODE menu, not to the title picture.
