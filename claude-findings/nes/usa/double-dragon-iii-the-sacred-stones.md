# Double Dragon III - The Sacred Stones (U)

Double Dragon III - The Sacred Stones (USA).nes

- MD5: dcfd9a784b0ecb993dc2fa3b57353669
- SHA1: c4eb74e7364e8baf70ed7370ea4bae5ac2eaeaa6
- SHA256: ef9c9b34b8665846b2c63da943dab66054882f84bf2466c3b963cd04286f9e59

## Secrets

### Skip the opening

Hold exactly **A + B** on controller 1 while the first screen (the licence) ends.

Not tried yet: this comes from reading the game's code. The Japanese version does not have it.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FF5F, RESET $FF84, IRQ $E173.

Status: **from code.** Nothing was run.

Buttons: `$99` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 $EDED: `$99` = $C0 leaves before the opening. A menu for the makers in the pause (next level, health and so on, $F6DF) is still there, but a byte in the ROM ($FFF6 = 0) switches it off.
