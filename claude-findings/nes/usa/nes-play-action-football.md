# NES Play Action Football (U)

NES Play Action Football (USA).nes

- MD5: 8963316342b5ebbaa8ff4511d65da5d8
- SHA1: 85f94405f407073ed746067b694288519725da77
- SHA256: 1e7f3886f6d92e8ae53473e255ac25d202abebeccd92da15b9f8b25ede391966

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 118, 8x16K PRG, 16x8K CHR. NMI $EF17, RESET $E250, IRQ $8014.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$C8`/`$C9` held (four-player pads `$CA`/`$CB`), `$CC`-`$CF` new, `$C4`-`$C7` by side. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
