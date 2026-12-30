# Dr. Jekyll and Mr. Hyde (U)

Dr. Jekyll and Mr. Hyde (USA).nes

- MD5: 227f103fd1c00e9e7dc69ed726c9da2f
- SHA1: ef507e1b672593e68c655c35b6211f10d979064d
- SHA256: fc9f83df8e71954941d781289c4b8486c53fccfaa85a2c5c9d065df624c917a6

## Secrets

### Test mode

You need two controllers.

1. Wait until the title with START is complete.
2. Press **B** on **controller 2**.
3. On controller 1 press **Up, B, Right, Left, Down, Right, Left, A, B, Right, Select, B, Down, Start**. After a wrong button the normal game starts.

The game begins as usual, but:

- **Life:** when it is empty, it fills up again and you go on.
- **A on controller 2, as Jekyll:** the stage is finished at once. In stage 6 this shows the ending, with the wedding.
- **B on controller 2, as Jekyll:** hold it for some seconds, and Jekyll turns into Hyde.
- **B on controller 2, as Hyde:** hold it, the meter fills up and Hyde turns back into Jekyll.
- **A on controller 2, as Hyde:** Hyde goes back to where he began.

Hyde can still die, also in the test mode: in our tests the lightning hit him after he had walked on for a moment, and the game was over. What exactly calls the lightning was not followed.

Confirmed: tried in the emulator, except **A** as Hyde, which comes from reading the code. The ending was reached by setting stage 6 by hand.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $D0FF, RESET $D066, IRQ $D257.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$1E`/`$20` held, `$21`/`$22` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Input: bank 2 $A140 (B on controller 2), loop $A1D5, table $A010; `$04A5` = 1.
- Empty life: $E410 jumps to $E420 (fill up) instead of $E415 (death). $E7BE also skips the death at the edge of the screen.
- Jekyll: $C848 tests A (next stage, `$1A`; stage 6 goes to $CB4F, the ending) and $C85B tests B.
- Hyde: $E78A tests A (`$7B`-`$7E` = 0, his place) and $E79C tests B (meter $E47D, until he is Jekyll again).
- The ending with the wedding: bank 2 $8021 wants `$04A5` or `$0496`.

The death by lightning does not test `$04A5`.

### Test notes

Seen in MesenCE: `$04A5` = 1; A as Jekyll took `$1A` from 1 to 2 and 3; an empty life ran $E420, and $E415 in a normal game; B turned Jekyll into Hyde and ran $E7A1 as Hyde, with the meter filling up; with `$1A` = 6, A gave the wedding and END. Hyde was killed by the lightning in the test mode more than once. A as Hyde was pressed twice, but its code did not run before the lightning came.
