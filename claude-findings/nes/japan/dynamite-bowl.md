# Dynamite Bowl (J)

Dynamite Bowl (Japan) (Rev 1).nes

- MD5: f5ce0475316fcecca92442bfbfa3aa79
- SHA1: ccb628a366e68a61fd26112c762554a8263f69b3
- SHA256: 2dc804b9b89a9ec35748eae109205fdccd485319ff73d7ecf7d62c9423f26f0d

Dynamite Bowl (Japan).nes

- MD5: e24a7d0ba7c1d70982cee1eb2d489770
- SHA1: e8420996ff89b930c8534c58e2f54c46bef13aaf
- SHA256: 4d62414bdac00f86b6ca4809ae3ef896f3a4003c1f39342217a9ce503b67341e

## Secrets

### Bowling in outer space

1. Hold **Select** while you switch the console on or press **Reset**, until the title screen appears. Let go.
2. Press **B, B, B, A**.
3. Press **Start**.

You bowl on a lane between the planets and the stars, and the pins fly through a ring of lights. **A** rolls the ball, and **B + Left** or **B + Right** steers it while it rolls. **Start** leaves.

Confirmed: tried in the emulator. (The lane was seen, and a ball was rolled. Steering comes from reading the code.)

### Special ways for the pins to fall

In a normal game:

- Hold **B + Up** when the ball hits the middle exactly.
- Hold **B + Down** when only two pins are left, probably the two at the far corners.

The pins then fall in a special way, probably more of them.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $9A00, RESET $9A04, IRQ $FFF9.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$0404` A, `$0405` B, `$0401` Select, `$0400` Start, `$0402`/`$0403` directions. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Space: $9A44 sets `$0212` = $FF; B adds 10 and A adds 1 to `$0213`, which must be 31 at Start ($B100), then bank 1 $C2B4.
- Pins: bank 1 $E609 (patterns $15, $16) and $E4C1 (pattern $1A).

Leftover: an editor for the patterns (bank 1 $EB6D) with no caller.

Seen in MesenCE (first release): the lane, and CONGRATULATIONS after a ball. Rev 1 has the same bytes.
