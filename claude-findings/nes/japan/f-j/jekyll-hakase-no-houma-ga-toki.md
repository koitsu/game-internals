# Jekyll Hakase no Houma ga Toki (J)

Jekyll Hakase no Houma ga Toki (Japan).nes

- MD5: dea3209b1fd62a5f2bca4efd36ccbdc5
- SHA1: eb2ebe8fd39a284d02d90e040a2f3d365d97ed53
- SHA256: 8c16ae84187aa35587f875023815f166864bbf91e92faff8a7a2c28a63a51122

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

Confirmed: the code, the skipped stage and the ending were tried in the emulator (stage 6 was set by hand). The rest was tried in the American version, which has the same code; **A** as Hyde comes from reading the code only.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $D12A, RESET $D094, IRQ $D283.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$1E`/`$20` held, `$21`/`$22` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 2 $A13D (B on controller 2), loop $A1D0, table $A010; `$04A5` = 1. Used at $C840, $DBAC, $E4F0, $E873 and $E8AC, in the same way as in the [American version](../../usa/a-e/dr-jekyll-and-mr-hyde.md).

### Test notes

Seen in MesenCE: `$04A5` = 1; A as Jekyll took `$1A` from 1 to 2; with `$1A` = 6, A gave the wedding.
