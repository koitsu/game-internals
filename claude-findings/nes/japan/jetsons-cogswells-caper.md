# The Jetsons - Cogswell's Caper (J)

Jetsons, The - Cogswell's Caper (Japan).nes

- MD5: b9095a2451c9acca9d208812b28f23bd
- SHA1: 431b4d8162893abf01b9250ee2e71d7c6df9c990
- SHA256: 52f1593d44359569cf61d01be6b0fb22d706e872f50e46e34f00eee01e94661a

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

Parts of a test mode of the makers are still in the game, but they cannot be used.

## Technical details

Mapper 48, 8x16K PRG, 32x8K CHR. NMI $C003, RESET $FFF0, IRQ $C006.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$00`/`$03` held, `$01`/`$04` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.

### Leftover

Flying with controller 2 is still in the ROM, but a jump at bank 5 $8248 skips it.
