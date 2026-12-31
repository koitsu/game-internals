# Mickey Mouse III - Yume Fuusen (J)

Mickey Mouse III - Yume Fuusen (Japan).nes

- MD5: e9194a767803ae7ef109211346af0e68
- SHA1: 174c2f41cb36ee23bfc44388a427a7d6b3be12b0
- SHA256: b1d8c243e2086e50cd70eb9f49ae28730a57b60908d728306a09a6dccd1a9343

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The Konami code is left over in the game, but it does nothing. The same leftover is in [Ghost Lion (U)](../../usa/f-j/ghost-lion.md).

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F391, RESET $E900, IRQ $F640.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $EC8E. new `$F5`, held `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Unused code

Bank 6 $BF63 looks for **Up, Up, Down, Down, Left, Right, Left, Right, B, A** (table $BF9D) and would then set `$0689` and `$068B` to 1 and play a sound.
Nothing in the ROM calls this routine, so the code does **nothing** in the game. The same leftover routine is in [Ghost Lion (U)](../../usa/f-j/ghost-lion.md).

### Result: no working secret button codes

There is no other table of buttons.
