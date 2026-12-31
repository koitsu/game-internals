# Super Mario Bros. 3 (J)

Super Mario Bros. 3 (Japan) (Rev 1).nes

- MD5: 565dcdc9268f6c9354a78ffb764a0a9b
- SHA1: e24fccaa0edf450cc677260cf615c6d0b4a45311
- SHA256: 408ed4586a8e5177e7597f265cf2e44dbbf78552338bc9ecda33f6ffedf70ec9

Super Mario Bros. 3 (Japan).nes

- MD5: 2cadff95770b0f0aba4a003209edcd8f
- SHA1: c181eaa6e750ddfc2c516fbba60e9a3e0e0a9c87
- SHA256: dba6e025f4e83f0ab055a758f0cb33baf5ac9d60fbaf97658967050c3556aede

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The [American version](../../usa/p-t/super-mario-bros-3.md) contains a debug menu that cannot be opened. The Japanese versions were not searched for it.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $F486, RESET $FF30, IRQ $F795.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 15 $FF16. new `$F5`/`$F6`, held `$F7`/`$F8`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.

The American version has an unreachable debug menu, see [there](../../usa/p-t/super-mario-bros-3.md). I did not search the Japanese versions for it.
