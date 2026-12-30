# The Blue Marlin (J)

Blue Marlin, The (Japan).nes

- MD5: 729062d5f2c5bb0194eee76ea76c77f7
- SHA1: a53670a4bb906453a1111e975af8159cbae424d0
- SHA256: f87ce902fa90be7f58bbae1c93a1e1c982a414eac27b99816b8b33530b56ae3d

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

Bank 7 $E2B7 jumps to the sound test at $FA12.
