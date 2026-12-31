# Whomp 'Em (U)

Whomp 'Em (USA).nes

- MD5: cc683378f7f3e1bea0783cf76102bef7
- SHA1: 230e01b318401e552f9dd17e210b91c0e1ef32f8
- SHA256: f2c39941c482f7c4200e4d01ec718235a42ab7c7c10fefb040a039736cc26789

## Secrets

### All six weapons and a jump to the end

1. In the first stage press **Select** for the status screen.
2. On **controller 2** press **A, B, Up, Down, Up, Down, A, B, Left, Right, Left, Right, A, B, A, B, A, A, A, A**. A jingle plays: you now have all six weapons. After a wrong button start again from the beginning.
3. Leave the screen and open it again with **Select**, then enter the same 20 buttons once more. By the code this jumps on to the last stage.

Confirmed in the emulator: steps 1 and 2. Step 3 is only from reading the code.

### More refills of your energy

On the status screen, some time after a stage has begun, hold **all four directions** at once: two on controller 1 (Up + Left) and the other two on controller 2 (Down + Right). By the code you then get three refills that are used when your energy runs out. It works once per stage.

Not confirmed: in our tries in the first stage nothing happened.

### Power-ups from the stage select

When you confirm a stage with **A** or **Start**, hold a direction on **controller 2**:

- **Left**: your next 8 hits are twice as strong.
- **Right**: the next 8 hits you take do half the damage.
- **Down**: both.

Not tried yet: this comes from reading the game's code.

### Let chance pick the first stage

On the stage select, before you have beaten a boss, press **A** on **controller 2**: the cursor spins. Press **A** again to stop it.

Not tried yet: this comes from reading the game's code.

### Sound test

1. On the title hold **A + B** on **controller 2** and press **Start** on controller 1.
2. Keep holding A + B for about five seconds, until BGM&SE appears. If you let go too early, the game starts again.
3. **Left / Right** choose a number, **A** plays it, **B** stops it, **Start** leaves.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FC20, RESET $FF01, IRQ $FF00.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$F5`/`$F6` new, `$F7`/`$F8` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Where the codes are

- 20 buttons: bank 1 $BE05, table $BE4B. The first time `$0651` = 6; the second time `$96` = $10 and `$97` = $80. Only while bit 0 of `$97` is set.
- Refills: bank 7 $C14A `lda $F7; ora $F8; cmp #$0F`, needs `$064D` not 0; `$98` = 3, used at bank 6 $8186.
- Power-ups: $DE11, `$9B` and `$9C` = 8. Roulette: $DD0C, $DDEE, $DCD6.
- Sound test: bank 0 $B56E, then $AF5B `and #$C0; cmp #$C0`, else reset.

A and B on both controllers together with Down in the sound test go on to $DA4C, probably the ending; not tried.

Seen in MesenCE (2026-12-26): `$0651` = 6 after the 20 buttons; the sound test counts 00, 01. For the refills `$064D` was set to 1 by hand; four ways of holding the directions left `$98` unchanged.

The Japanese version is [Saiyuuki World 2](../../japan/p-t/saiyuuki-world-2-tenjoukai-no-majin.md).
