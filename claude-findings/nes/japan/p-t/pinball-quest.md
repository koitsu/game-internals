# Pinball Quest (J)

Pinball Quest (Japan).nes

- MD5: 2db26dbf4fa69e9f075198a96c1f7f67
- SHA1: 81a0c1310c5da880cea5ce798eab103eba8935c9
- SHA256: 77f1c004e5dad8e481c0a93faa3460a41f92c2d9f7bc41833f2707aaf812bc5d

## Secrets

### Beach ball

Only for fun: on the CIRCUS table hold **A + B + Up** while the ball is in play. The ball looks like a striped beach ball until you lose it.

Confirmed: tried in the emulator. How long it lasts comes from reading the code.

## Technical details

Mapper 72, 8x16K PRG, 16x8K CHR. NMI $C495, RESET $C000, IRQ $C5C8.

Status: **read in the code; confirmed in MesenCE.**

Buttons: `$7A`/`$7F` held, `$7E`/`$81` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 6 $89C9.

Leftover: free movement of the ball ($E708); the game jumps over it.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): the table CIRCUS for one player. With A + B + Up held for 20 frames after the start of the ball it had stripes; without the buttons it stayed a small white ball.
