# Hi no Tori - Houou Hen - Gaou no Bouken (J)

Hi no Tori - Houou Hen - Gaou no Bouken (Japan).nes

- MD5: 6bcb33e53364a26a87b3c9506a1d1a47
- SHA1: 18f0a38e8308de395e65db8d172eee7e9dfc1f2a
- SHA256: ccb290a2b27f6184e6960b6e077ab4e3c3ee799c5e12fa86eb9076e096bab3d1

## Secrets

### 90 lives

All of this must be true at the same moment:

1. Your score is exactly **0023450**.
2. The clock shows exactly **100**. (It starts at 800.)
3. The hero stands at one exact place on the screen. It is in the left part, about a third of the way across and a little above the middle.
4. Hold exactly **A + B + Up + Right**.

The code does not ask for a certain stage.

Confirmed in the emulator, but only with the score, the time and the place set by hand. Nobody has done it in a real game yet.

### Hidden message

1. Hold **A + B** while you switch the console on or press **Reset**.
2. The game tests itself and shows HINOTORI ONE.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C091, RESET $C008, IRQ $C120.

Status: **from code; both secrets were run in MesenCE.**

Pad routine: the controllers are read at bank 7 $C903. `$F8` new, `$FA` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: 90 lives

**With a score of 0023450 and exactly 100 on the clock, stand at one exact place and hold exactly A+B+Up+Right** ($D6ED-$D720).

All of this must be true at the same moment:

- the score digits are 00 23 45 (`$0605`, `$0604`, `$0603`); the screen adds a 0 and shows 0023450
- the time left is 100 (`$060B` = 1 for the hundreds, `$060A` = 0 for the last two digits); it starts at 800
- the hero is at x = $50, y = $55 (`$0411`, `$0413`)

`$30` then becomes $90, which is 90 lives.

The code does not ask for a certain stage. An earlier version of this file took `$060A` and `$060B` for the stage and its part; they are the clock.

Seen in MesenCE, with the score, the time and the hero's place set by hand: `$30` becomes $90.

### Secret: checksum test

**Hold A+B while you switch on or press Reset** ($FDB4).

Seen in MesenCE: the screen says HINOTORI ONE.
