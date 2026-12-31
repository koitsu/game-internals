# Replicart (J) (disk)

Replicart (Japan).fds

- MD5: 1bab06ab58d3e80cc7b3a4864b332182
- SHA1: 46c894f532ab9a4b11dbc4166a8bb807253bdcf5
- SHA256: 45cb8bdece44bb55eadc698c29c0944298909c18a0cd9920a8cba669845c30bb

## Secrets

### Test mode

Hold exactly **A + B + Select + Start** while a game begins. By the code these then work during the game:

- **Select + Right**: probably finish this stage;
- **Select + Left**: switch something on and off (what was not found out);
- **Select + Down**: probably switch a protection of the player on and off.

Not tried yet: this comes from reading the game's code.

## Technical details

Status: **read in the code.** Nothing was run.

`$56` held, `$59` the buttons of the game. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code (file 11)

$6208: `$56` = $F0 is stored in `$EF`. $6D90, only with `$EF` set:

- `$59` = $24 changes `$4E` over; while it is 1, `$4D` is set to 1 again and again;
- `$59` = $22 changes `$7F` over and calls $970E;
- `$59` = $21 sets `$4C` = $F0, or `$40` = $0D when `$40` is $0C.

That `$4D` protects the player and `$4C` ends the stage is concluded from the code only.
