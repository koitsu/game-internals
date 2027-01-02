# Moe Pro! '90 - Kandou Hen (J)

Moe Pro! '90 - Kandou Hen (Japan).nes

- MD5: 7e97cbbce696d20b2e3c0fbd68004d47
- SHA1: 76b2c679a6e0a67650fcd767b6a1e482d0cbe4fe
- SHA256: 27679be64180abf00914964341fd7857e4eb9ec0145e938424579b0ce5dd9a77

## Secrets

### Very high fly balls

Hold **A + B** on controller 1 while you switch the console on or press **Reset**. Some of the balls that are hit now fly almost straight up, and the camera follows them into the sky above the stands. It stays until the next Reset.

It does not happen with every hit. Controller 2 cannot do it.

Confirmed: seen in the emulator, but with a hit that we chose by changing the game in the emulator's memory. In a normal game it was not waited for.

## Technical details

Mapper 18, 16x16K PRG, 16x8K CHR. NMI $C120, RESET $FE00, IRQ $C1CD.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 15 $C9A7. New buttons in `$31` and `$32`, held ones in `$33` and `$34`. Bank 15 $C22D copies them to `$35` to `$38`, sorted by the team at bat.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Very high fly balls

- Bank 15 $C026, after Reset: `$33` and $C0 equal to $C0 makes `$0370` = 1.
- Bank 14 $9B44: with `$0370` not 0 the lists of flying balls come from the table at $A658 instead of the one at $A646.
- Bank 15 $D19A: with `$0370` not 0 the camera follows the height of the ball.

Seen in MesenCE (1 January 2027): A + B on controller 1 at Reset gave `$0370` = 1, on controller 2 it stayed 0. With the same chosen hit `$7E` was $3C and the camera went up over the stands; without the code `$7E` was $20 and the ball was ordinary.

[Bases Loaded 3](../../usa/a-e/bases-loaded-3.md) has the same secret, with `$0371`. The same test was not found in Moe Pro! Saikyou Hen, Shin Moero!! Pro Yakyuu and Bases Loaded 1, 2 and 4.

The other uses of the buttons are ordinary: menus, throwing, batting, running and the pause.
