# Cosmo Genesis (J)

Cosmo Genesis (Japan).nes

- MD5: 858add221184d96a8545a935cc976afe
- SHA1: 73c658e6306d0b7cfd8e35e2c4ffddf8ddb6689b
- SHA256: fc9a67e74b62b67055f7aeb135ef03a8e25a6358df81008f0ac211075a1a9f1a

## Secrets

### Start with the mission already done

You start the game with nothing left to destroy.

1. Switch the console on.
2. Press **Reset** exactly **5 times**. Do not switch off.
3. Hold **Select** on controller 2.
4. Press **Start** on controller 1.
5. Keep Select held until the take-off scene is over.

In the American version, [Star Voyager](../../usa/p-t/star-voyager.md), a "congratulations" message then runs across the screen. Whether it also does here was not checked.

Confirmed: tried in the emulator. With 6 Resets, or without Select, it does not work.

### Find the faint signal

Somewhere on the map lies a hidden place, where the game says FAINT SIGNAL RECEIVED. Controller 2 can show you where it is.

1. Fly into an **asteroid belt** (the message says ENTERING ASTEROID BELT).
2. Press **A** or **B on controller 2**.
3. The target on your map jumps to the hidden place.

It works once in each asteroid belt, and not when you carry a starbomb: then the same buttons fire it, as the game itself tells you.

Confirmed: tried in the emulator; being in the asteroid belt was set by hand.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $E2B0, RESET $8100, IRQ $F7B4.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 1 $E23E. Buttons held in `$15` (controller 1) and `$16` (controller 2).
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: mission already done, by pressing Reset 5 times

1. Power on, then press **Reset 5 times**. Do not switch off.
2. Hold **Select on controller 2**, press Start on controller 1, and keep Select held until the take-off scene is over.

You start the game with nothing left to destroy. In the American version, Star Voyager, a "congratulations" message then runs across the screen.

How it works: `$9E` is the number of targets left. It normally starts at 9 and goes down by one during play. With the code it starts at 0. The start-up code looks for `54 57` at `$07FE` (bank 0 $814F). After power-on it is not there and `$07FD` becomes 1; each Reset adds one. When a game starts, bank 1 $D465 wants `$07FD` = exactly 6 and Select (`$FA` = $04) in `$16`, the buttons of controller 2. It also sets `$79` and `$7B` to 8, but that is the normal start position.

Seen in MesenCE: with 5 Resets and Select on controller 2, `$9E` is 0. With 6 Resets, or with no button, it is 9. The message itself was only looked at in [Star Voyager](../../usa/p-t/star-voyager.md), which has the same code.

### The faint signal

Bank 1 $D148 (the same code as in the American version) runs in every picture of the flight: a button of controller 2 (A or B) counts once (`$E9`, cleared when you enter a place). Without a starbomb (`$E8` = 0) and with `$9D` not 0 (in an asteroid belt), it looks through the map of 10 x 10 places for the kind $0B and puts its position into `$78` and `$7A`, the target.

Seen in MesenCE (1 January 2027): `$9D` = 1 by hand, then A on controller 2: the target went from 0/0 to 7/2, where the only $0B of the map was. Control with `$9D` = 0: it stayed at 0/0. The messages were only read in the American version.

The other uses of the buttons are flying, shooting, the map, the pause and the title.
