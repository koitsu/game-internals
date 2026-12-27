# Baltron (J)

Baltron (Japan).nes

- MD5: 91117e009aef14e590761ad7f1d8a378
- SHA1: 09e1668c94c0fc75fc452b39b6a11857ad94a757
- SHA256: 07fcff9ca56cf5477d068ffd8de98adb8e4c9019defcdbd432bbc2c94ca70ff7

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

**B + Up** and **B + Down** fire special weapons, which cost energy.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8003, RESET $8000, IRQ $8006.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$02` held, `$03` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
