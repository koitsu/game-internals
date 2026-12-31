# 10-Yard Fight (J) (PRG0)

10-Yard Fight (Japan).nes

- MD5: 1378270f6cf90095b7fea1e6648503a4
- SHA1: 2a91760c828b26adc765ba9b0322fb770089e391
- SHA256: 82e8e0cc827e061ff9d5707ec60a2658acbd47814b29ab58b122e526bc949149

10-Yard Fight (Japan) (Rev 1).nes

- MD5: 1e2ec36ed66519dd03a52f1847e9d56d
- SHA1: 5b073d8dfffe1fef85a047c2b7b063f9451c9350
- SHA256: 7861d4e443dd02d9c06442d135ce64c098b772359a94708a52006a061709cf0c

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $83BB, RESET $8000, IRQ $8436.

Status: **from code, not yet run.**

Pad routine: the controllers are read at $CD11. raw `$EB`/`$EC`, previous `$ED`/`$59`, new `$E9`/`$EA` (pad 1 / pad 2). The 16K program runs at $8000, so the routine's working address is $8D05.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button codes

There is no table of buttons, no counter of correct presses and no combination of held buttons that does anything special.
Start and Select work the title screen, and Start pauses the game.
Unlike the [American version](../../multi/10-yard-fight.md), this one has no level choice screen.

### Reset

No signature in RAM and no reset trick.

### Version: PRG1

Same result: no secret button codes. All 23 uses of the button variables are the same as in PRG0; the code only moved by a few bytes (pad routine $CD0E).
