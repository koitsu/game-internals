# Laser Invasion (U)

Laser Invasion (USA).nes

- MD5: 4b40eb953bb31807e0ddbc579a1621a0
- SHA1: 761a7962316c0fa5118da0413964bd5c5f7b635f
- SHA256: e5857b6fc4c286fc90cce5801ea55bfcc22c4ce8543545c88201d56c1fec4f37

## Secrets

### Extra scene after the ending

1. Finish the game. When the last screen of the ending is about to end, hold exactly **A + Up + Left** on controller 1.
2. Instead of the start of the game another scene comes. You move something with the **d-pad**, **Select** changes its picture. What it is, is not known yet.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 5, 8x16K PRG, 16x8K CHR. NMI $E072, RESET $E001, IRQ $F010.

Status: **from code.** Nothing was run.

Buttons: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 2 $BAB7: `$F7` = $8A when the time `$BF` runs out. The same check is in [Gun Sight](../../japan/f-j/gun-sight.md).
