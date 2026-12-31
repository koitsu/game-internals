# Famicom Jump II - Saikyou no 7 Nin (J)

Famicom Jump II - Saikyou no 7 Nin (Japan).nes

- MD5: 47910069aa92dcac1b0fa4929cc7ceff
- SHA1: bc1f74fe4ef3d6c2bbf3e30dcc72b7619c1fa348
- SHA256: e8914e73c2c2e6ddc2bd4021eaf215e446fba70e5561021cb83250adcfa949fe

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 153, 32x16K PRG, no CHR ROM. NMI $0502, RESET $FF83, IRQ $C68F.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 31 $CCE8. `$24`, `$25`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80 (the pad routine shifts them in from the other side).

### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
