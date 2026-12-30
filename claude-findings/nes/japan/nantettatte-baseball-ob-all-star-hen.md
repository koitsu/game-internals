# Nantettatte!! Baseball - OB All Star Hen (J)

Nantettatte!! Baseball + Nantettatte!! Baseball - Ko-Game Cassette - OB All Star Hen (Japan).nes

- MD5: b56bac2b61a59c31de5870f3b0fc6375
- SHA1: 81eb1f8bb76e4060d2bb803b35bccd18f7370269
- SHA256: afbf83ba8d57dab24c47bbac639e70062b3d5ac391b7ceb812838b2f5d3a356b

## Secrets

### Names of the makers

1. On the title screen press **Up, Down, Left, Right, Up, Down, Left, Right, B, B, B, A**.
2. A page headed STAFF appears. After it the game starts again.

This is the same code as in [the game alone](nantettatte-baseball.md).

Confirmed: tried in the emulator.

## Technical details

Mapper 68, 9x16K PRG, 16x8K CHR. NMI $534E, RESET $464F, IRQ $0054.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $903F. `$A7`, `$A8`; new `$A9`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the main game with the small extra cassette attached.

### Secret: the names of the makers

The same code as in [the game alone](nantettatte-baseball.md): on the title screen press **Up, Down, Left, Right, Up, Down, Left, Right, B, B, B, A** (bank 5 $93E9, table $9419).

Seen in MesenCE (26 December 2026): the code opens the STAFF page. It was entered once PUSH START was showing, about 900 frames after switching on.
