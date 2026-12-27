# Ghost Lion (U)

Ghost Lion (USA).nes

- MD5: 4030be9b71f3c7b17f81c028093b1a65
- SHA1: 85cbd2673b686c40fe823140cd114db6f223ee12
- SHA256: 0caba7ce915e33b35ab943ff4c7e4034d92d9ac351d00f72193ffe0dc0c06c43

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The Konami code is left over in the game, but it does nothing.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FFEA, RESET $FFED, IRQ $FFE9.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $F7CF. new `$F5`, held `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Unused code

Bank 6 $BF45 looks for **Up, Up, Down, Down, Left, Right, Left, Right, B, A** (table $BF7F) and would then set `$0689` and `$068B` to 1 and start music $25.
Nothing in the ROM calls this routine, so the code does **nothing** in the game. The same routine is in other games from the same makers.

### Result: no working secret button codes

There is no other table of buttons.
