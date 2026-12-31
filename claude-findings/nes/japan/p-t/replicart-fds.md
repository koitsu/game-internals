# Replicart (J) (disk)

Replicart (Japan).fds

- MD5: 1bab06ab58d3e80cc7b3a4864b332182
- SHA1: 46c894f532ab9a4b11dbc4166a8bb807253bdcf5
- SHA256: 45cb8bdece44bb55eadc698c29c0944298909c18a0cd9920a8cba669845c30bb

## Secrets

### Test mode

1. Go to the screen AREA SELECT.
2. Press **A + B + Select + Start** at the same moment and hold them.
3. Turn the disk over when the game asks for side B. Keep holding until the train is on the screen.

Now these work while you play:

- **Select + Right**: go to the next stage;
- **Select + Down**: you cannot be hurt; the same buttons switch it off again;
- **Select + Left**: probably switches your shots on and off, which normally need an item.

Confirmed in the emulator, except what Select + Left does: that comes from reading the code. It does not protect you.

## Technical details

Status: **read in the code; confirmed in MesenCE.**

`$56` held, `$59` the buttons of the game. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code (file 11)

$6208: `$56` = $F0 is stored in `$EF`. $6D90, only with `$EF` set:

- `$59` = $24 changes `$4E` over; while it is 1, `$4D` is set to 1 again and again;
- `$59` = $22 changes `$7F` over and calls $970E;
- `$59` = $21 sets `$4C` = $F0, or `$40` = $0D when `$40` is $0C.

$6D90 is not run during the opening scene with the train. `$7F` is also set to 1 at $7396 when the thing with the number $CB is touched; $7351 makes shots ($970E) only while it is 1.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): with the four buttons pressed on AREA SELECT `$EF` was F0; when they were pressed only after the disk was turned, it stayed 0. Select + Right: `$40` from 1 to 2 and the next stage. Select + Down: `$4D` = 1, and after three times 400 frames of driving against the walls the lives `$5B` were still 3. In the same drive without it one life was lost, with Select + Left two.
