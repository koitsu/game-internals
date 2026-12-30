# Nantettatte!! Baseball - '91 Kaimaku Hen (J)

Nantettatte!! Baseball + Nantettatte!! Baseball - Ko-Game Cassette - '91 Kaimaku Hen (Japan).nes

- MD5: b08ecbf7c0ac498a2398d5ca8f887e6f
- SHA1: f70853fe7f5cc2b16b28e070774cf092460aba48
- SHA256: 280ef7ef79eb30ce9c259e91c441c43244daf5f76d42d24669ac5c8937d67b91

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
