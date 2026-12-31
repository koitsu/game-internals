# Yoshi no Cookie (J)

Yoshi no Cookie (Japan).nes

- MD5: 95dd612b12e364f360358d1719ba4ca4
- SHA1: f392cb891b98019b0621034d9c2f40474bc2f0ff
- SHA256: b0fe3825b4496cd7bfd7a5ddadd9f93456698ad646010076e71579b6108b55cd

## Secrets

### Start at round 11 to 99

The menu of the one-player game normally only lets you start at round 1 to 10. For the later rounds:

1. Set the speed to **HI** and the music to **OFF**.
2. Go to the line ROUND and choose **10**.
3. Hold **Up** and press **Right**. The number becomes 11.
4. Let go. Now **Left** and **Right** choose any round from 1 to 99 (Left from 1 goes to 99).

Another way: with HI and OFF, stay on the line ROUND, hold **Up** and tap **Select**. Each tap adds 1, also beyond 10.

The way with Up and Select was tried in the emulator with this version; it works. The way with Up and Right was only tried with the American version.

The American version, [Yoshi's Cookie (U)](../../usa/u-z/yoshis-cookie.md), has the same code.

## Technical details

Mapper 4, 8x16K PRG, 8x8K CHR. NMI $C5BB, RESET $F6C2, IRQ $D2CF.

Status: **read in the code; tried in MesenCE.**

Buttons: `$CC` new, `$CE` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- 16K bank 3 $8C89-$8CD1: on the first line (`$04A8` = 1), with speed `$A1` = 3 and music `$0487` = 4, Up (08) and Select (20) held in `$CE` and something newly pressed: `$040B` (round) + 1. After 99 (63 hex) it goes to 1.
- Bank 3 $8F0F-$8F37: when Right brings the round to 11 (0B), the same settings and Up held let it stay there. Otherwise it goes back to 1.
- In both cases round 11 sets `$A5` to FF, and from then on $8ED3 and $8F0F no longer stop at 10.

### Seen in MesenCE

Up and Select ten times: `$040B` = 0B, `$A5` = FF, both kept after Start.
