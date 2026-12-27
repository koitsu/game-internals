# Golf (U)

Golf (USA, Asia) (En).nes

- MD5: 60b8bcef41b64d5721eadfbbf5f2be85
- SHA1: e4d19030b4b165e880e9e376211dcbc1a7ae0e01
- SHA256: 394159ec889b5c2f07dd27dfda65b3a518d85ad4b7f54f3d2d5e7eee31393dd3

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C0A6, RESET $C000.

Status: **from code, not yet run.**

The game has no stored pad byte. It reads the controller bit by bit where it needs a button: $C59D (A and the D-pad of
the player whose turn it is, `$7A`), $CFF6 and $D070 (A, during the swing) and $DAAE (title: Select and Start of
controller 1).

### Result: no secret codes found

| Where | What it does |
|---|---|
| $C59D | Up/Down choose the club, Left/Right aim. B, Select and Start are read and thrown away |
| $CFF6, $D070 | A stops the swing meter |
| $DAAE | Title: Select moves through three modes, Start begins |

Nothing counts presses or compares a sequence.

### Reset

RESET sets everything up again without looking at the pad. No Reset counter.
