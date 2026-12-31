# Zunou Senkan Galg (J)

Zunou Senkan Galg (Japan) (En).nes

- MD5: dbc9184b2610550caa134590667a461a
- SHA1: d645319daf51c89a25abf69699fd75d8b9f3de81
- SHA256: 996510932abb21856add056158d101cd7701ba1d4f11efed8919c4f2356f1058

## Secrets

### Endless lives

1. On the title screen press **A, A, Down, Left, Right, Right, Right, B, Up, Up, Up, Up**.
2. Press **Start**.

After a wrong button the code does not work until the title screen comes again. Select does no harm.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $82BB, RESET $8000, IRQ $834C.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 0 $937D. new `$1E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: endless lives

On the title screen press **A, A, Down, Left, Right, Right, Right, B, Up, Up, Up, Up** (bank 1 $FA76, table $FAF4), then Start. `$C4` = 0, and the game skips the instruction that takes away a life
(bank 0 $80F0: `dec $72`), so you have **endless lives**.

One wrong button blocks the code until the title screen comes again. Select may be pressed in between.

Seen in MesenCE (26 December 2026): with the code `$C4` = 0. A ship was lost and `$72` was still 3; $80F0 ran, the `dec $72` at $80F8 did not. Without the code `$72` went from 3 to 2 and on to GAME OVER within 2100 frames. Nothing was set by hand.
