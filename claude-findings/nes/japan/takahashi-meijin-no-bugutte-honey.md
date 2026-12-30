# Takahashi Meijin no Bugutte Honey (J)

Takahashi Meijin no Bugutte Honey (Japan).nes

- MD5: b8c4209b834c286054bb8f67cc59db52
- SHA1: edf8d2de88e32c0116612a31fc28ce8a20d18f0a
- SHA256: 2a1a2e5d5ecef767e17a5fd9b418559698f7b480d64acf93091debc4b8766725

## Secrets

### Continue after a game over

1. At GAME OVER, while the tune is still playing, hold any **direction** and press **Start**.
2. You go on with 3 lives.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 66, 8x16K PRG, 4x8K CHR. NMI $80D2, RESET $808C, IRQ $808C.

Status: **from code.** Nothing was run.

Buttons: `$5C` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Continue

Bank 0 $8DAC-$8DBE: Start and one of the directions in `$5C` while `$2A` is negative; `$81` = 3.
