# RoboCop 2 (U)

RoboCop 2 (USA) (Rev 1).nes

- MD5: 603ad74ad9b24fcf42b48885318978b1
- SHA1: 41ca89aa7e9ca116afaea7291a5e97e289efe66c
- SHA256: ee6796fd8e729ebb9653cdc66d71fdac6e791d1d0eefaaabf91be6e496513402

RoboCop 2 (USA).nes

- MD5: ed19458f734353f21ed2d96a7e3c395c
- SHA1: 076df283cbf99c82479c9112295d96e074e78167
- SHA256: b9f4669cf7dbd97023b5bda28ac103e17830963da3745ff2847f0716b6137013

## Secrets

### Level select

You need two controllers.

1. On the title screen hold **Up + Right** on controller 1 and exactly **Down + Left** on **controller 2**.
2. Press **B** on controller 1 once for each level that you want to skip. A sound plays every time. **A** goes back to the first level.
3. Let go. The arrow has moved; bring it to **CONTINUE**. (START would begin at the first level.)
4. Press **Start**.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FE51, RESET $FF64, IRQ $FE7F.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$44`/`$46` held, `$45`/`$47` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$EB08 (first release), $EB0B (Rev 1): `$44` and #$09, `$46` = $06; B raises the level `$59` (0 to 13, then 0 again), A sets it to 0.

Seen in MesenCE (first release): three presses, then CONTINUE began at the fourth level, with the orders for the "OCP sludge plant complex".
