# Top Gun - Dual Fighters (J)

Top Gun - Dual Fighters (Japan).nes

- MD5: 1012cd7faf8afaef8c0ec96c4c4931d9
- SHA1: b1ad5f40f63620c4dbafcfd37c780599763b5643
- SHA256: e7ec21ef1621527e76375ec5cfabb49e657da12e1248a85fdd511da36fff38cf

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The Konami code on controller 2 is left over in the game, but it does nothing.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E8EA, RESET $E875, IRQ $03E9.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $EA43. `$00`-`$05`, new `$F5`/`$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Unused code

Bank 4 $B53B looks for **Up, Up, Down, Down, Left, Right, Left, Right, B, A** on **controller 2** (table $B530) and would set bit 7 of `$03F6` and play a sound. That bit makes the game count `$45` up by three
instead of one ($E855). I found no call of the routine, so the code does **nothing** in the game.

### Result: no working secret button codes

The table at $91CB belongs to the flight, not to a code.
