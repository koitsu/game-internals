# Star Voyager (U)

Star Voyager (USA).nes

- MD5: 481ef36d5d73d4c27e1cc2458beadf0a
- SHA1: b784b1da747e5f628d0227667556602acaa7d32a
- SHA256: 6e9531f32b0a00a8f58aa6174982d1a658915f8831c2cbf27a52ba949498297f

## Secrets

### Mission already done: press Reset 5 times

1. Switch the console on. Then press **Reset 5 times**. Do not switch off.
2. Hold **Select** on **controller 2** and press **Start** on controller 1.
3. Keep Select held until the take-off scene is over.
4. Nothing is left to destroy. After a short time the message "CONGRATULATIONS ... STAR VOYAGER!" runs across the screen.

It must be exactly 5 times. If you then dock, the ending probably comes; that was not played.

Confirmed: tried in the emulator.

The Japanese version, Cosmo Genesis, has the same secret.

### Find the faint signal

Somewhere on the map lies a hidden place, where the game says FAINT SIGNAL RECEIVED. Controller 2 can show you where it is.

1. Fly into an **asteroid belt** (the message says ENTERING ASTEROID BELT).
2. Press **A** or **B on controller 2**.
3. The target on your map jumps to the hidden place.

It works once in each asteroid belt, and not when you carry a starbomb: then the same buttons fire it, as the game itself tells you.

Confirmed: tried in the emulator; being in the asteroid belt was set by hand.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $E2B0, RESET $8322, IRQ $F79B.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 1 $E24C. Buttons held in `$15` (controller 1) and `$16` (controller 2).
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: mission already done, by pressing Reset 5 times

1. Power on, then press **Reset 5 times**. Do not switch off.
2. Hold **Select on controller 2**, press Start on controller 1, and keep Select held until the take-off scene is over.

You start the game with nothing left to destroy. After a short time the ending message runs across the screen: "CONGRATULATIONS ... STAR VOYAGER! RETURN HO...".

How it works: `$9E` is the number of targets left. It normally starts at 9 and goes down by one during play. With the code it starts at 0. The start-up code looks for `54 57` at `$07FE` (bank 0 $8371). After power-on it is not there and `$07FD` becomes 1; each Reset adds one. When a game starts, bank 1 $D56C wants `$07FD` = exactly 6 and Select (`$FA` = $04) in `$16`, the buttons of controller 2. It also sets `$79` and `$7B` to 8, but that is the normal start position.

Seen in MesenCE: with 5 Resets and Select on controller 2, `$9E` is 0 and the message appears. With 0, 4 or 6 Resets, with no button, or with Down instead of Select, `$9E` is 9; without a button there was no message.

From code only: when you then dock (`$039F` = 5), bank 1 $C9E5 goes to $A171 because `$9E` is 0. That is probably the ending; it was not played.

The Japanese version, Cosmo Genesis, has the same secret.

### The faint signal

Bank 1 $D25C runs in every picture of the flight: a button of controller 2 (A or B) counts once (`$E9`, cleared when you enter a place). Without a starbomb (`$E8` = 0) and with `$9D` not 0 (in an asteroid belt), it looks through the map of 10 x 10 places for the kind $0B and puts its position into `$78` and `$7A`, the target.

Seen in MesenCE (1 January 2027): `$9D` = 1 by hand, then A on controller 2: the target went from 0/0 to 8/4, where the only $0B of the map was. Control with `$9D` = 0: it stayed at 0/0.

The other uses of the buttons are flying, shooting, the map, the pause and the title.
