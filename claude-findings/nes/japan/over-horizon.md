# Over Horizon (J)

Over Horizon (Japan).nes

- MD5: ceac1db1c9c09e5b48018812983d1a26
- SHA1: 943846994d89a5f8d0bffcc7ea829523f71fbc03
- SHA256: 7e69554b4b977abe6b700ad6d0e783662e690dee0a6762828615621697106bc6

## Secrets

All of these are done while the game starts: hold the buttons, press **Reset**, and keep holding for about a second.

### Sound test

Hold **Up + Select + Start** on controller 1 at Reset. When the title menu appears, a menu with BGM, S E, FADE OUT and EXIT takes its place, and you can listen to the music and the sounds. **Left** and **Right** change the number.

Confirmed: tried in the emulator.

### Strange pictures

Hold **A + B** on controller 1 at Reset. The letters of the score screen change into a wavy script, and the first enemies look different (round heads instead of machines).

Confirmed: tried in the emulator.

### Skip to the next stage

Hold **A + B + Right** on controller 2 at Reset. In the game, hold **A** on controller 2 and press **Select** on controller 1 to go straight to the next stage, as often as you like.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C006, RESET $FFB0, IRQ $C003.

Status: **read in the code; all three tried in MesenCE.**

Pad routine: the controllers are read at bank 7 $CE5C. Buttons in `$8A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

The buttons are read once at boot, at bank 7 $D6A6. `$8A`/`$8D` = buttons held on controllers 1 and 2, `$89`/`$8C` = their direction as a number (table $CE72: 0 up, 2 right, 4 down, 6 left, FF none).

- $D6AD `and #$C0; cmp #$C0` sets `$E1` = 1. At $D495 that adds $50 to the first four picture banks of a stage.
- $D6B5 Select + Start with direction 0 sets `$6C9E` = $0D; bank 0 $B936 turns this into the sound menu (state $0E, `$E7` music 0 to 13, `$E8` sound 0 to 29).
- $D6C4 A + B with direction 2 on controller 2 sets `$E1` = 2. $DA7C: Select on controller 1 together with A on controller 2 takes the next stage from the list at $DAAB.

### Test notes

`$E1` became 1 and 2, `$6C9E` became $0E. With the stage skip `$74` went from 00 to 0C and the next stage was shown. Select + Start without Up does nothing.
