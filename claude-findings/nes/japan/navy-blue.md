# Navy Blue (J)

Navy Blue (Japan).nes

- MD5: e83dbe68d157a9db3992d17a6758deda
- SHA1: b9acaab71975f6d2a1892d29dd4437201cd69701
- SHA256: 311172816358e69375c1892e6d637f3b46e4470291eb3cc8aca8a5be9a73a7f6

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The Konami code is left over in the game, but it does nothing.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C003, RESET $FFD8, IRQ $C006.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $D0FA. new `$30`, held `$31`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Unused code

Bank 6 $B040 looks for **Up, Up, Down, Down, Left, Right, Left, Right, B, A, Select** (table $B07D) and would play two sounds. I found no call of it, so it does **nothing** in the game.

### Result: no working secret button codes

There is no other table of buttons.
