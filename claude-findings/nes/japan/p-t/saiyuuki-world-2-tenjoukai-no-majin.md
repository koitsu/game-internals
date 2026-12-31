# Saiyuuki World 2 - Tenjoukai no Majin (J)

Saiyuuki World 2 - Tenjoukai no Majin (Japan).nes

- MD5: a6f8a507d54b73cef3f57b9b11a5c486
- SHA1: c48437016b20ecc28f7673d82c91441982d685a2
- SHA256: 0a3719985f89bbc0931f65ee41e0a6770cb2375df6f164e561db4e27da4aa3f1

## Secrets

### All six weapons and a jump to the end

1. In the first stage press **Select** for the status screen.
2. On **controller 2** press **A, B, Up, Down, Up, Down, A, B, Left, Right, Left, Right, A, B, A, B, A, A, A, A**. A jingle plays: by the code you now have all six weapons. After a wrong button start again from the beginning.
3. Leave the screen and open it again with **Select**, then enter the same 20 buttons once more. By the code this jumps on to the last stage.

Not tried yet: this comes from reading the game's code. Steps 1 and 2 work in the American version, Whomp 'Em.

### More refills of your energy

On the status screen, some time after a stage has begun, hold **all four directions** at once: two on controller 1 (Up + Left) and the other two on controller 2 (Down + Right). By the code you then get three refills that are used when your energy runs out. It works once per stage.

Not confirmed: in the American version nothing happened in our tries.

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

Not tried yet: this comes from reading the game's code. It works in the American version.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $FC20, RESET $FF01, IRQ $FF00.

Status: **from code.** Nothing was run.

Buttons: `$F5`/`$F6` new, `$F7`/`$F8` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Where the codes are

- 20 buttons: bank 1 $BDF9, table $BE3F (`cpx #$14`).
- Refills: bank 7 $C147. Power-ups: $DE0E-$DE2E. Roulette: $DD09, $DDEB, $DCD3.
- Sound test: bank 0 $B58C, $AF5B.

A and B on both controllers together with Down in the sound test go on to $DA49, probably the ending; not tried.

The American version is [Whomp 'Em](../../usa/u-z/whomp-em.md).
