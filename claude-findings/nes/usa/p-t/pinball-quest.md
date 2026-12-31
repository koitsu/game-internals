# Pinball Quest (U)

Pinball Quest (USA).nes

- MD5: 38947cf48384dafee7ede5d5a10cbf3a
- SHA1: affff44070c037adc9a907ed1293ec96068d5a8a
- SHA256: 50c20528b4cb345a2d90b04bc16dff6c846a904b56570bebcb261562ec1f134b

## Secrets

### Beach ball

Only for fun: on the CIRCUS table hold **A + B + Up** while the ball is in play. The ball looks like a striped beach ball until you lose it.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C4B7, RESET $FFC0, IRQ $C5D7.

Status: **from code.** Nothing was run.

Buttons: `$7A`/`$7F` held, `$7E`/`$81` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 6 $89C9. The table and the look of the ball were judged from the code and the graphics.

Leftover: free movement of the ball (about $E7CD); the game jumps over it.
