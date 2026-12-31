# Battletoads (J)

Battletoads (Japan).nes

- MD5: 29d6c90056f824b0102b0231f881e126
- SHA1: 1c7543cedaac393991474f5762cdd1859ab8549c
- SHA256: d9cc5c7c90d1f72f517650b7190081cf7ad0000eb73b21cc7b3c64055e09fb54

## Secrets

### 5 lives instead of 3

1. On the title screen hold **Down + A + B**, and nothing else.
2. Press **Start** while you hold them.

Confirmed: tried in the emulator.

### More continues

1. On the title screen hold **Down + Left** and nothing else.
2. Press **Start** while you hold them. The number of continues is then 9 instead of 4. You cannot use it together with the code for 5 lives.

The American version does not have this.

Confirmed in the emulator: the game sets the number to 9. That it counts the continues comes from reading the game's code.

## Technical details

Mapper 7, 16x16K PRG, no CHR ROM. NMI $FF8C, RESET $FFCF, IRQ $FF5B.

Status: **from code, compared with the American version, and run in MesenCE.**

Pad routine: the controllers are read at bank 0 $8D62. Buttons in `$04A2`, `$29`, `$2B`, `$041B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The code is the same as in the [American version](../../usa/a-e/battletoads.md): 8 of 9 places named there are in this ROM too. The only missing one is the pause check.

Seen in MesenCE (26 December 2026): `$11` (lives) is 5 with the buttons.

Bank 1 $A619: held directions exactly $06 (Down + Left) give `$0E` = 9 instead of 4, for each player. Seen in MesenCE (26 December 2026): `$0E` = 9 with the buttons.
