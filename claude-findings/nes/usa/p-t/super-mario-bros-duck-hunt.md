# Super Mario Bros. + Duck Hunt (U)

Super Mario Bros. + Duck Hunt (USA).nes

- MD5: 64de01b0e87c86e096a69eb31ab04001
- SHA1: 34cc76e21cc631b38b17acdf5266fed5c7f506df
- SHA256: ded208cee37d9a0b48fd7bf41930c6d115e13bead5b07aa1a0a2ec02f7d430ca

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

The code is the same, at the same addresses, as in [Super Mario Bros.](../../multi/super-mario-bros.md).

Seen in MesenCE (2026-12-26): with `$07FD` = 4, A + Start began in world 5 (`$075F` = 4).
