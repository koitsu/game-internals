# Flying Warriors (U)

Flying Warriors (USA).nes

- MD5: a83a7c055229ff0c6ac574265db9de8f
- SHA1: 543c41b1409513b077bf3e0e873ff6b7d7187be3
- SHA256: e9434c4a5816926e3a766e0cdf9c6a81acec21ad9b148dbb88a2364a1bc1b8d5

## Secrets

### Skip the opening

While the stars and the names of the makers are shown before the title, hold exactly **A + Select**. The title appears at once. Start alone does not do this.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F4CD, RESET $F436, IRQ $F462.

Status: **read in the code; tried in MesenCE.**

`$28` held, `$2A` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 2 $B28C: `$28` = $05 while `$80` is 1 to $0B puts $0C in `$80` (the step of the opening).

### Test notes

`$80` went from 02 to 0D and the title was shown; without the buttons, and with Start and A, it stayed 02.
