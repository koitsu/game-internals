# Tetris 2 (U)

Tetris 2 (USA).nes

- MD5: c1584f3dbcdf9a4e0bcc611e6143f05a
- SHA1: ae5380d4e861176c79a423221bbb0699e3de8e3e
- SHA256: 6bfbc5b887d03cd53b7460fbef0e0ac76785af59ace9348c0676439b79d1b3ed

## Secrets

No secret that you can use was found. The game has a music test, but nothing in the finished game opens it.

The rest of the game was only checked by a script, and nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C68F, RESET $FFD0, IRQ $C710.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $C326. Buttons in `$31`, `$32`, `$74`, `$75`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

The open points were read by hand later; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: MUSIC TEST. They can be part of an ordinary menu; no button code that leads to them was found.

### The music test cannot be reached

MUSIC TEST is part $0D of the program (start bank 0 $80E9, controls $825A: Left/Right 0 to $3F, A plays, B stops, Start leaves; tables bank 7 $C7F9 and $C84D). The only code that chooses it is `lda #8D; sta 4B` at bank 2 $8430. Nothing jumps or branches to that place. The same is true for part $0C ($8428).
