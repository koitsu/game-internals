# Sky Kid (U)

Sky Kid (USA).nes

- MD5: fc56cd651ea62f4d2557fcd251565c51
- SHA1: f4de46b612680e8f830883489c62343ebaad4e90
- SHA256: 0c706f7ce023a5f4d2c88266853eec325c8bcfedd06574ab20528d2df328ab40

## Secrets

### Continue at the last mission

You need two controllers.

1. After a game over wait for the title screen. Do not press Reset.
2. Hold **Down + Left** on **controller 2** and press **Start** on controller 1.

You begin at the mission you had reached. Do not try it right after switching on.

Not tried yet: this comes from reading the game's code. It works in the Japanese version, which has the same code.

## Technical details

Mapper 1, 2x16K PRG, 16x8K CHR. NMI $F429, RESET $F212, IRQ $F212.

Status: **from code.** Nothing was run.

Buttons: `$54`/`$55` held, `$56`/`$57` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$FA62 `lda $55; and #$06; cmp #$06` jumps over the place that sets the mission `$22` and its number on the screen `$23` back.
