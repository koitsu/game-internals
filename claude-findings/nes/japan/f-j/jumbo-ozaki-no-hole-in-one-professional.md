# Jumbo Ozaki no Hole in One Professional (J)

Jumbo Ozaki no Hole in One Professional (Japan).nes

- MD5: 5543859e7831419ce94a461066dbcb3f
- SHA1: 7068ead753a4512aeed20a9ea17100034d608854
- SHA256: e26b1b5e42668a8f905f1c16c94518f5012dcfe3e14508ab82158af71537c56e

## Secrets

### Much longer shots

1. On the shot screen press **B**, so that the course is shown larger. Without this the trick does not work.
2. Hold **Up + Left** on controller 1.
3. Press **Down + Right** on controller 2, both in the same moment.
4. A **2** appears above the golfer. The ball now flies faster and further.

Do it again to switch it off; the screen then shows 1. The setting stays even after you switch the console off.

In the test the same swing flew 385 yards with the code and 213 yards without.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C05A, RESET $C000, IRQ $C045.

Status: **from code; the switch and the longer flight were run in MesenCE.**

Pad routine: the controllers are read at bank 7 $D236. `$08`/`$09` new, `$06`/`$07` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: longer shots

**On the shot screen press B, so that the course is shown larger. Then hold Up+Left on controller 1 and press Down+Right on controller 2** ($CB5A). Both directions on controller 2 must
arrive in the same frame.

It switches `$6089` between 0 and 1, and the screen shows 1 or 2. With 2 the ball is moved twice per frame (bank 6 $85A2) with
another strength (bank 6 $8F11), so it flies faster and further. `$6089` is in the saved area, so it stays after switching off.

Seen in MesenCE: a 2 appears above the golfer and `$6089` is 1. In the normal view of the hole the same buttons only change the club and the
aim, so B is needed first. The same swing with the 1 wood on hole 1 flew **385 yards with the code and 213 without**. (That long ball flew past the
hole, 337 yards away, into a bunker.)
