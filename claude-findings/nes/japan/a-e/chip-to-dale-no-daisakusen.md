# Chip to Dale no Daisakusen (J)

Chip to Dale no Daisakusen (Japan).nes

- MD5: a97bdcf2dfd53ace46ff94315efd597c
- SHA1: d488c43131d494a3302f8d468037629072c4c1a5
- SHA256: d1baf0c5dc52e2cf396d1bd7591829409adad177e008ed3ba67e01bf5e6c12d3

## Secrets

### Give up

1. During play press **Select**. The game pauses.
2. Press **A** and **B** at the same moment. The question GIVE UP? comes.

Not tried yet in this version: the same code is in the game, and it works in the American version.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FFE0, IRQ $FFE0.

Status: **from code.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C16D. Buttons in `$0580`, `$14`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 2 $89C9: `$14` = $C0 goes to $A597. See the [American version](../../usa/a-e/chip-n-dale-rescue-rangers.md).
