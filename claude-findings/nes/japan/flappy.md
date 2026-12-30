# Flappy (J)

Flappy (Japan).nes

- MD5: b00bf480be85fe2b252dd5afcd72685f
- SHA1: c48c63305afcd6c7bf3cf6868626767d9fcf7855
- SHA256: e46adc5b0157f6c117c0ce1e31ff052ca3f7cae0265cb4c959f487ea2a360f3b

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8003, RESET $8007, IRQ $8006.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$27`/`$28` held, joined after $A270. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The game tests single buttons. **Start + Select** in a stage gives it up (0:$8293). The passwords come from a table at 0:$B99C, one for every five stages.

Reset does not clear everything: when `$72` is $34, the program keeps the high score area and the last stage (0:$8026). It does not count resets.

### Leftover

With `$84` = $56 the program would record the buttons ($81B8), and with $78 play them back ($81A0). Only 0 was found being written to `$84`.
