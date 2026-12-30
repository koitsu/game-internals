# Kyuukyoku Harikiri Stadium III (J)

Kyuukyoku Harikiri Stadium III (Japan).nes

- MD5: 6b2ad2f0a1db214417ec8e73e6275ebc
- SHA1: dd1833dd9a2fec664d23a64694723c352aa0213b
- SHA256: 85b16b31524236eaddcc5c844cd2bec6f0a74c3bdf3bca9ebaa3bdf2379b7eb4

## Secrets

### More money for your own team

When you begin a **new** team of your own, hold **Start + Right** and choose it with **A**. By the code the team starts with about 80,000 instead of 30,000 to spend.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 82, 8x16K PRG, 32x8K CHR. NMI $E0DF, RESET $E000, IRQ $E127.

Status: **from code.** Nothing was run.

Buttons: held `$F7`/`$F8`, new `$F5`/`$F6`. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Money

Bank 3 $831D `lda $F7; cmp #$91`: the first digit `$0507` is 8 instead of 3.

All four directions on controller 2 at Reset start a memory test (bank 7 $F35B). A normal controller cannot do that.
