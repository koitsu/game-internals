# Tiger-Heli (J)

Tiger-Heli (Japan).nes

- MD5: 1fb5c86c0ae66f598f6bd1c54b089ca9
- SHA1: 4d86190038e2cb1ea549b998efdb063649b08f19
- SHA256: fa9c32b711ed8ae3b9393d8e301da8035b5dae7d26238bd72b224ebc8dee1591

## Secrets

### Continue

1. When the game is over, hold **A + B** on controller 1 until the game over screen ends.
2. The next game starts at once, at the stage you had reached. The score and the lives start over.

Confirmed: tried in the emulator. The later stage was set there by hand.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $80A9, RESET $8004, IRQ $8004.

Status: **read in the code; confirmed in MesenCE.**

Pad routine: the controllers are read at bank 0 $820A. Buttons in `$4C`, `$07AC`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

$B797: `$4C` with both A and B sets `$E9` to $FF and jumps to the start of the game at $B6FB, which then keeps the stage number. See the [American version](../../usa/p-t/tiger-heli.md).

Seen in MesenCE (31 December 2026): `$0521` = 2 by hand, then all helicopters were lost. With A + B held `$E9` was $FF and the next game began over a town. Without them `$E9` was 0 and the title came back.
