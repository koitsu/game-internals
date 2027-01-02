# Fighting Golf (J)

Fighting Golf (Japan).nes

- MD5: 20fe23d3be4116691cbba39b7a371f04
- SHA1: 32a90cfa0d6b3c58309a11d307761a4189ee894e
- SHA256: 80def3c06cbe3d74bc08a55cee493e651b89b2e7ff3c6517fca9fae316381090

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C079, RESET $C000, IRQ $C0B7.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 7 $C140. New buttons in `$1E` (controller 1) and `$1F` (controller 2), held ones in `$1A` and `$1B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Each test wants one button, or one of a few: the title, the demo and the menus ($C696, $C6E5, $F6B1), the choice of club and direction ($C72D to $C779), the shot, and the pages with the scores ($FEAC). `$C3` is a copy of the new buttons of the player whose turn it is ($F967); for a computer player the program writes its own "buttons" there.

[Lee Trevino's Fighting Golf](../../usa/k-o/lee-trevinos-fighting-golf.md), the American version, has the same 23 tests of `$1E`, and no secret either.

Reset clears the memory. There are no names or passwords.
