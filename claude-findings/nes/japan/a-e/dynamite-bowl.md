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

In a normal game, while the second ball rolls:

- Hold **B + Up**. A straight ball must only just touch the outermost place where it still hits pins. More of the pins that are left then fall, even all of them. In the test the bowler stood 29 steps left of the middle; by the code 29 steps to the right works too. (**Left** and **Right** move the bowler before the first **A**. With **B** held as well he moves faster.)
- Hold exactly **B + Down** when only the two pins at the far corners are left (the 7-10 split). Graze the left pin at its outer edge. It flies across the lane and knocks down the other one: a spare.

It does not work every time: the ball must hit the right spot. B + Up also needs a first ball that hit the middle well, and it needs a second ball without a curve.

B + Down is confirmed: tried in the emulator with the buttons alone. The same ball without B + Down left the right pin standing.

B + Up is confirmed on the left side: tried in the emulator with the buttons alone. The first ball left four pins. With B + Up the second ball knocked down all four (a spare); the same ball without B + Up knocked down only one. The right side comes from reading the code: the bowler never stood on exactly the right step there.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $9A00, RESET $9A04, IRQ $FFF9.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$0404` A, `$0405` B, `$0401` Select, `$0400` Start, `$0402`/`$0403` directions. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Space: $9A44 sets `$0212` = $FF; B adds 10 and A adds 1 to `$0213`, which must be 31 at Start ($B100), then bank 1 $C2B4.
- Pins: bank 1 $E609 (patterns $15, $16) and $E4C1 (pattern $1A).

Leftover: an editor for the patterns (bank 1 $EB6D) with no caller.

Seen in MesenCE (first release): the lane, and CONGRATULATIONS after a ball. Rev 1 has the same bytes.

Seen in MesenCE (30 December 2026): second ball, four pins left, `$05A9` = $FF, `$0458` = 3, `$042D` = $30 and `$0536` = 0 written by hand at $E5D1. With B + Up $E635 ran and `$0536` was $15; without them `$0536` stayed 0. `$05A9` is only set to $FF at $E517 (`$0536` = $0A and `$041A` even). In the space lane this place was not reached.

Seen in MesenCE (31 December 2026): first release, nothing set by hand. The first ball left pins 7 and 10 (`$0371` and `$037D` = $71). The second ball grazed pin 7, `$0536` = $14. With B + Down $E503 ran, `$0536` became $1A and both pins fell. Without buttons and with B + Up $E503 did not run. With another hit (`$0536` = $12) B + Down did nothing. Rev 1 was not run; it has the same code.

- B + Up in detail: the first ball must give `$0536` = $0A with an even `$041A`. For the second ball `$0458` = 3, `$042D` = 3x, and `$0536` must be 0 (right edge, becomes $15 at $E635) or $14 (left edge, becomes $16 at $E64D). `$0536` comes from the table at $E393 with the place of the ball, (`$0503` - $3E) / 2. The bowler is moved at $D95A (`$0434`; `$0457` goes up or down by 2).
- Seen in MesenCE (31 December 2026): first release, nothing set by hand. Bowler at `$0434` = $56, ball at `$0503` = $5B, `$0536` = $14. With B + Up $E64D ran, `$0536` became $16 and the score was 6 and a spare; without it `$0536` stayed $14 and the score was 6 and 1. On the right side `$0434` = $90 gave $94 and $92 gave $8F; the right place is $91 and was never hit.
- Rev 1 has the same code for B + Up 19 bytes further on (compared byte for byte; only jump addresses differ). It was not seen working there: the same presses give other throws.
