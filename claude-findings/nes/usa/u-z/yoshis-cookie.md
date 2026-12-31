# Yoshi's Cookie (U)

Yoshi's Cookie (USA).nes

- MD5: 47a1eca2a0b5942149fafb4ad883f61e
- SHA1: b19b67e59dd6bab7977e24e0052de7b48ae214a4
- SHA256: ea416fff4a2d207236aa31a7abd2d41f06fe0a53486f485b109ed127be11a45a

## Secrets

### Start at round 11 to 99

The menu of the one-player game normally only lets you start at round 1 to 10. For the later rounds:

1. Set the speed to **HI** and the music to **OFF**.
2. Go to the line ROUND and choose **10**.
3. Hold **Up** and press **Right**. The number becomes 11.
4. Let go. Now **Left** and **Right** choose any round from 1 to 99 (Left from 1 goes to 99).

Another way: with HI and OFF, stay on the line ROUND, hold **Up** and tap **Select**. Each tap adds 1, also beyond 10.

Confirmed: tried in the emulator. Round 11 and round 99 were chosen and started; both ways were tried.

The Japanese version, [Yoshi no Cookie (J)](../../japan/u-z/yoshi-no-cookie.md), has the same code.

## Technical details

Mapper 4, 8x16K PRG, 8x8K CHR. NMI $C5C8, RESET $F6DD, IRQ $D2E7.

Status: **read in the code; tried in MesenCE.**

Buttons: `$CC` new, `$CE` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- 16K bank 3 $8C89-$8CD1: on the first line (`$04A8` = 1), with speed `$A1` = 3 and music `$0487` = 4, Up (08) and Select (20) held in `$CE` and something newly pressed: `$040B` (round) + 1. After 99 (63 hex) it goes to 1.
- Bank 3 $8F0F-$8F37: when Right brings the round to 11 (0B), the same settings and Up held let it stay there. Otherwise it goes back to 1.
- In both cases round 11 sets `$A5` to FF, and from then on $8ED3 and $8F0F no longer stop at 10.

### Seen in MesenCE

Up and Select ten times: `$040B` = 0B, `$A5` = FF, then the screen "ROUND 11". 98 times: 63 (hex), kept after Start. Up and Right at 10: 0B; then 0C, and Left from 1 to 63. Right at 10 without Up: 01.
