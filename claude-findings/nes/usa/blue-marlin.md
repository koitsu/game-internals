# The Blue Marlin (U)

Blue Marlin, The (USA).nes

- MD5: a98a5b81ecc643bf55db238283d6895a
- SHA1: 44a5c6011f86ee7e71a1e0efabcf2382a7f90ef6
- SHA256: 2e093f3de9c0edffb48047e83fc79c4374a8fd8aa5af1a1fd13526caeab9aa0c

## Secrets

### Sound test

1. Hold **Select + Start** while you switch the console on or press **Reset**.
2. The buttons:
   - **Up** and **Down**: number of the sound
   - **Left** and **Right**: a second number
   - **A**: play, **B**: fade out, **Start**: silence
   - **Select**: leave and start the game

Confirmed: tried in the emulator. (That the screen opens; what the single buttons do comes from reading the code of the American version.)

### Change the tournament

When you have won all four tournaments, **Select** changes the tournament on the tournament screen.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E124, RESET $E000, IRQ $E1B4.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$46` held, `$48` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 7 $E315 `and #$30; cmp #$30` jumps to the sound test at $FA27. Numbers `$EA` and `$EB`, buttons in the table $FAC1. Tournament: bank 0 $BDC4, won tournaments in `$079E`-`$07A1`.
