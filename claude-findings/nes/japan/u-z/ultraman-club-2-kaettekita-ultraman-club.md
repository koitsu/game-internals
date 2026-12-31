# Ultraman Club 2 - Kaettekita Ultraman Club (J)

Ultraman Club 2 - Kaettekita Ultraman Club (Japan).nes

- MD5: 1e479bfe8e4d3c36de37dfb96aa8e68c
- SHA1: b031678ec59993e12f84e42e9244e8ab5ce26b4d
- SHA256: 22f8bd05c4d742cd37866d1054e5daa323d8c16ea5c0881512ba5f49589c1909

## Secrets

### Sound test after the ending

1. Finish the game and wait until the ending is over and the title logo stays on the screen.
2. Press **A + B** together on **controller 2**. Controller 1 does nothing here.
3. The sound test comes. On controller 1: **Up** and **Down** change the number (0 to 80), **A** plays it, **B** stops it, **Start** or **Select** leaves.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C01B, RESET $FF6E, IRQ $D9EF.

Status: **read in the code and tried in MesenCE.** The ending was not reached by playing: its last part was started by changing memory.

The controllers are read at bank 7 `$D031`: `$09`, `$0A` held, `$07`, `$08` new (controllers 1 and 2). Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Sound test

- Bank 7 `$C09A` picks a routine by the state `$48`. State 11 (`$C177`) starts state 7, the ending (bank 5 `$B775`), which has six steps in `$49`. State 11 is set by the story at bank 6 `$A2A5`.
- The last step, bank 5 `$BF5F`, moves the logo in and then waits at `$BFCA`-`$BFD7` until `$0A` (controller 2) AND `$C0` is `$C0`. Then `$48` = 8.
- State 8 is bank 1 `$B92F`: the number is `$044B` (0 to `$50`). `$B98A` (A) puts it in `$07FF` and calls the music routine, `$B993` (B) puts 0 there, `$B99B` and `$B9AB` are Up and Down, `$B9B9` (Select, Start) goes back to state 0.
- MesenCE, with `$48` set to 11 and `$49` to 5: A + B on controller 1 did nothing; A + B on controller 2 gave state 8. Up, Up, A played number 2, Down, A number 1, B gave 0, and Start went back to the start. The text on the screen was damaged in this test, probably because the ending was started from the wrong place.
