# Nangoku Shirei!! - Spy vs Spy (J)

Nangoku Shirei!! - Spy vs Spy (Japan).nes

- MD5: bfb103c79648955a9dcfb2c3c190495d
- SHA1: 5f1ebdf65aeedaee4f08fed18f61beb700581654
- SHA256: b4fd0445870cffd33d8899a4debd8772f1c01e3881af141f26fc1a3772f5f3fa

## Secrets

### Shout to stop the computer's spy

For this you need controller 2 of a real Famicom, which has a microphone.

1. Play against the computer.
2. Hold **A** or **B** on **controller 2** and shout into the **microphone**.

The computer's spy stands still for about five seconds. You can do it again as soon as the spy moves.

It does nothing when two players play, and it does not work in one of the levels.

Confirmed: tried in the emulator. The spy stood still from 4:56 to 4:51 on the clock; without the noise it kept moving. With two players nothing happened. The level where it does not work is from the code.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $EF65, RESET $CB9F, IRQ $CC9B.

Status: **read in the code; tried in MesenCE.**

Buttons: `$F5` / `$F6` new, `$F7` / `$F8` held (controller 1 / 2). Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 6 $800E runs for each spy; only when bit 7 of `$66,x` is set (a spy of the computer) does it go on.
- $8019: not when `$0460` (the level) is 2.
- $8025: `$F8` and C0 (A or B on controller 2), then bit 2 of $4016, the microphone, is read nine times. If there is noise, `$06A1` = FF.
- $8050: while `$06A1` is not 0 it counts down and the buttons of the computer's spy (`$F6`, `$F8`) are cleared.

The first game, [Spy vs Spy](../p-t/spy-vs-spy.md), and its American version were read before; this game is another program.
