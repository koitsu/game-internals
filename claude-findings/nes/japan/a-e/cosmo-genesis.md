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

The rest of the game was only checked by a script, which found no button codes.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $E2B0, RESET $8100, IRQ $F7B4.

Status: **from code; the Reset secret was run in MesenCE.** Only the Reset part was read; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 1 $E23E. Buttons in `$15`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: mission already done, by pressing Reset 5 times

1. Power on, then press **Reset 5 times**. Do not switch off.
2. Hold **Select on controller 2**, press Start on controller 1, and keep Select held until the take-off scene is over.

You start the game with nothing left to destroy. In the American version, Star Voyager, a "congratulations" message then runs across the screen.

How it works: `$9E` is the number of targets left. It normally starts at 9 and goes down by one during play. With the code it starts at 0. The start-up code looks for `54 57` at `$07FE` (bank 0 $814F). After power-on it is not there and `$07FD` becomes 1; each Reset adds one. When a game starts, bank 1 $D465 wants `$07FD` = exactly 6 and Select (`$FA` = $04) in `$16`, the buttons of controller 2. It also sets `$79` and `$7B` to 8, but that is the normal start position.

Seen in MesenCE: with 5 Resets and Select on controller 2, `$9E` is 0. With 6 Resets, or with no button, it is 9. The message itself was only looked at in [Star Voyager](../../usa/p-t/star-voyager.md), which has the same code.

### Button codes: none found by the scan

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
