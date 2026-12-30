# Cyberball (U)

Cyberball (USA).nes

- MD5: 7f752b85907af6d06d8becc5d624715f
- SHA1: b260faf00c5d8352245b3f915c0d97cdc5808003
- SHA256: fdeb9d26aea065312418346784aeaadbf92fba94618c3675492fb1423d3de9dc

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F3BF, RESET $E000, IRQ $F5AE.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: read into one variable for each player. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All button uses that were found are ordinary. A + B + Select + Start on either controller goes back to the start ($E858).
