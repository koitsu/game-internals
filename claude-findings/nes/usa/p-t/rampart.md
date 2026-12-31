# Rampart (U)

Rampart (USA) (Jaleco).nes

- MD5: d8a125d2429d18ad2703605705205562
- SHA1: 2c87d0b39b5814152afa2be7a5aa5d3382553245
- SHA256: e23a230ea2e35e4777f9a564e6e8e6c082cf5739cee1b27156b306e1e89ced55

## Secrets

All three are done while the game is paused, and need both controllers. First press **Start** so that "Paused" is shown.

### End the phase at once

1. Hold **A + B + Select** on controller 1.
2. Tap **Select** on controller 2 at least **6** times.
3. Let go and press **Start**. The time of this phase is over.

Confirmed: tried in the emulator.

### Win the battlefield

1. Do the same, but tap **Select** on controller 2 at least **10** times.
2. Press **Up** (on controller 1 or 2), then **Start**.

The game shows BLUE ARMY CONQUERS.

Confirmed: tried in the emulator.

### Step by step

1. Hold **A + B + Select** on controller 1.
2. Tap **Down** on controller 1 at least **5** times.
3. From now on the game stands still and moves by one step each time that you press **Start**.

Partly confirmed: in the emulator the picture stood still, and the count was right.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FB3C, RESET $FEE7, IRQ $F36D.

Status: **read in the code; tried in MesenCE.**

`$95`/`$96` held on controllers 1 and 2, `$99`/`$9A` new, `$9D` new on either. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

The pause is in bank 7 at $CDED to $CEE0 (it runs at $8DED).

- `$95` & $27 = $07 with `$9A` = $04 adds one to `$A2`; `$95` & $27 = $27 with Down new adds one to `$A3`.
- `$A2` from 5 on: Select on either controller sets `$C9` (the seconds) to 0. From 10 on: Up sets `$AD` = $0F, the winner. Leaving or entering the pause with `$A2` exactly 5 does this too ($8DFA).
- `$A3` from 5 on: $8E0A waits for Start after every frame.
- A + B + Select + Start on either controller starts the game anew (bank 4 $81D1).

`japan/rampart` is another program and has none of this.

### Test notes

During the choice of the castle: 7 taps gave `$A2` = 7 and `$C9` = 0; 11 taps gave `$A2` = 0B, and Up `$AD` = 0F, followed by BLUE ARMY CONQUERS; `$A3` = 9 stopped the game.
