# The Last Starfighter (U)

Last Starfighter, The (USA).nes

- MD5: 3ff67720718fc56c9c1b60b32157b7f7
- SHA1: 801241e145b73092102ef66e5ef1748c089b4813
- SHA256: e044e4cea98c63a1af5f31440a48ff9f607238ab80be80d5d32f13163b989a6e

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8006, RESET $8081, IRQ $8067.

Status: **read in the code; no secret found.** All calls of the pad routine and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: bank 0 $8150, called through $8124 and $8126. `$09`/`$0A` = controller 1/2 held, `$06` = directions held and the other buttons new.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The nine calls are the menu (Select chooses 1 or 2 players, $8B27), the game with its pause ($9F04), waiting for a button, and the name for the high scores ($A257). The name is not compared with any other.
