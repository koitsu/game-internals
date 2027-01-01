# Tetris Flash (J)

Tetris Flash (Japan).nes

- MD5: 2f9d902e84dd3ff7b1223d7edb727e2a
- SHA1: 973f120d91b1c13d3e0c4d84955d88351e401b7b
- SHA256: 364db5c145d2697e443bef827d36725520669c0b13e9b0cd721cc50829656327

## Secrets

No secret that you can use was found. The game has a music test, but nothing in the finished game opens it.

The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C68F, RESET $FFD0, IRQ $C710.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 7 $C326. Buttons in `$31`, `$32`, `$74`, `$75`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The music test cannot be reached

As in the American version ([Tetris 2](../../usa/p-t/tetris-2.md)), MUSIC TEST is part $0D of the program. The only code that chooses it is `lda #8D; sta 4B` at bank 2 $845F. Nothing jumps or branches to that place. The same is true for part $0C ($8457).

The button tests use `bit` with a mask in A, on `$74` and `$75` (new presses of the two players). All are single buttons, or "any of these buttons". They are the same as in the American version, except for one menu.
