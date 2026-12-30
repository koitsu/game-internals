# Super Mario Bros. + Duck Hunt (Europe, Asia)

Super Mario Bros. + Duck Hunt (Europe, Asia) (En).nes

- MD5: 33ee2814b6b450cd2f9634c25d3d0314
- SHA1: 639288fa545594d742ce7acb251ff4f5990c6134
- SHA256: f9c263815ea90e629242f93746f26cbe13e42a553d03c9cc204e492a8a91b619

## Secrets

### Continue in the world you died in

Super Mario Bros.: after a game over hold **A** on the title and press **Start**. You begin at the first level of the world you died in.

Confirmed in the emulator: the world was set by hand.

### Choose the world after finishing the game

Super Mario Bros.: after the ending in world 8 press **B**. On the title each press of **B** now changes the world.

Not tried in this version. It works in the single cartridge, and the code is the same.

## Technical details

Mapper 66, 4x16K PRG, 2x8K CHR. NMI $C086, RESET $8000, IRQ $C000.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$06FC`/`$06FD` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Super Mario Bros.

The code is the same, at the same addresses, as in [Super Mario Bros.](super-mario-bros.md).

Seen in MesenCE (2026-12-26): with `$07FD` = 4, A + Start began in world 5 (`$075F` = 4).
