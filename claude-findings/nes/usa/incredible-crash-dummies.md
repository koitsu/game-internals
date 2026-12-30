# The Incredible Crash Dummies (U)

Incredible Crash Dummies, The (USA).nes

- MD5: 45caa6a59e609f6afbf87c887381155e
- SHA1: 7764ecaf423cac124d5d55dd9488961c8ec5df58
- SHA256: fba4af35ba01e72ba07831d8b0541964c8a5363fb927015b6068f1e9b55b2cdb

## Secrets

### Stage select

1. On the ONE PLAYER / TWO PLAYER screen press **Right, Right, Up, Left, Up, Right, Down, B, A, Select**. A sound plays.
2. Press **Start**. The game says "AHHH! YOU'RE NO DUMMY" and shows a list from 11 to 52. For example, 22 is level 2, stage 2.
3. Choose with **Down** and press **Start**.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $07FD, RESET $E102, IRQ $07FA.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $E5B2. `$2A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: a hidden screen at the start of a game

On the title screen press **Right, Right, Up, Left, Up, Right, Down, B, A, Select** (bank 1 $B6B7, table $B6E8). A sound plays and bit 7 of `$06D4` is set.
When you start, the game first runs an extra routine ($C017, $C9DC), which draws something and waits. From code only I think it is a **stage select**; not certain.

Seen in MesenCE (26 December 2026): enter the code on the ONE PLAYER / TWO PLAYER screen. After Start the game says **"AHHH! YOU'RE NO DUMMY"** and shows a list: 11, 12, 21, 22, 31, 32, 33, 41, 51, 52. Down chooses, Start begins: 22 gave "LEVEL 2 STAGE 2, THE FUN HOUSE". So it is a **stage select**.
