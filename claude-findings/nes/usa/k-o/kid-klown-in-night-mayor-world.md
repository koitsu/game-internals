# Kid Klown in Night Mayor World (U)

Kid Klown in Night Mayor World (USA).nes

- MD5: 2f60769f5215c484c027ece4bbe81ac6
- SHA1: f68d403131483fa8cbf253eeea98786a78ad8664
- SHA256: 0579687aa156ee065f7785453b9615001cd7b0a0fbc2be14df8115b361b5ccfd

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The Konami code is left over in the game, but it does nothing. The same leftover is in [Ghost Lion (U)](../f-j/ghost-lion.md).

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F39C, RESET $E8C0, IRQ $F64E.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $EC4E. new `$F5`, held `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Unused code

Bank 6 $BF60 looks for **Up, Up, Down, Down, Left, Right, Left, Right, B, A** (table $BFA2) and would then set `$0689` and `$068B` to 1 and play a sound.
Nothing in the ROM calls this routine, so the code does **nothing** in the game. The same leftover routine is in [Ghost Lion (U)](../f-j/ghost-lion.md).

### Result: no working secret button codes

There is no other table of buttons.
