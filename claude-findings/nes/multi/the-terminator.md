# The Terminator (USA, Europe)

Terminator, The (USA, Europe).nes

- MD5: 0b644a48b28649c8ca5988fe9190cc7e
- SHA1: aa97b923de879b42dd70d00335c8196cff38d6a8
- SHA256: 27df17f71da3ba43e6f55afb24a1892239eae26580e6cfee55d0793edf93e570

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

A code for endless lives on controller 2 is left over in the game, but it does nothing.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FED5, IRQ $C1D3.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C587. new `$0413` (1), `$0414` (2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Unused code

Bank 6 $BCF3 looks for **B, B, Up, Left, A** on **controller 2** (table $BD34) and would then switch `$0538` on and off. With `$0538` = 1 the game does not take away a life
($801F, $E560, $FD30: `dec $0532` is skipped), so it was a switch for **endless lives**. Nothing calls this routine, so the code does **nothing** in the game.

### Result: no working secret button codes

There is no other table of buttons.
