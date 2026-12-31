# Gun Sight (J)

Gun Sight (Japan).nes

- MD5: b21c3d1149514ef495e4e81d8dd02d01
- SHA1: 9490bc82dbf6bed96de896e141a76ad8fd87388d
- SHA256: ad7e7042d6a68f1b108c3acb7bdfcb308f09ea09fa29de59d70e6a54483f1c4c

## Secrets

### Extra scene after the ending

1. Finish the game. When the last screen of the ending is about to end, hold exactly **A + Up + Left** on controller 1.
2. Instead of the start of the game another scene comes. You move something with the **d-pad**, **Select** changes its picture. What it is, is not known yet.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 5, 8x16K PRG, 16x8K CHR. NMI $E06D, RESET $E001, IRQ $F013.

Status: **from code.** Nothing was run.

Buttons: `$F5` new, `$F7` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 2 $BABE: `$F7` = $8A when the time `$BF` runs out. The same check is in [Laser Invasion](../../usa/k-o/laser-invasion.md).
