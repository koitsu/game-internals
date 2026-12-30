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

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $E2B0, RESET $8322, IRQ $F79B.

Status: **from code; the Reset secret was run in MesenCE.** Only the Reset part was read; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 1 $E24C. Buttons in `$15`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: mission already done, by pressing Reset 5 times

1. Power on, then press **Reset 5 times**. Do not switch off.
2. Hold **Select on controller 2**, press Start on controller 1, and keep Select held until the take-off scene is over.

You start the game with nothing left to destroy. After a short time the ending message runs across the screen: "CONGRATULATIONS ... STAR VOYAGER! RETURN HO...".

How it works: `$9E` is the number of targets left. It normally starts at 9 and goes down by one during play. With the code it starts at 0. The start-up code looks for `54 57` at `$07FE` (bank 0 $8371). After power-on it is not there and `$07FD` becomes 1; each Reset adds one. When a game starts, bank 1 $D56C wants `$07FD` = exactly 6 and Select (`$FA` = $04) in `$16`, the buttons of controller 2. It also sets `$79` and `$7B` to 8, but that is the normal start position.

Seen in MesenCE: with 5 Resets and Select on controller 2, `$9E` is 0 and the message appears. With 0, 4 or 6 Resets, with no button, or with Down instead of Select, `$9E` is 9; without a button there was no message.

From code only: when you then dock (`$039F` = 5), bank 1 $C9E5 goes to $A171 because `$9E` is 0. That is probably the ending; it was not played.

The Japanese version, Cosmo Genesis, has the same secret.

### Button codes: none found by the scan

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
