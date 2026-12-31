# Spot - The Video Game (U)

Spot - The Video Game (USA).nes

- MD5: 27619ec57908d0942309047f2eac80cc
- SHA1: c7571a5a7dd989727522e89667fb806b69b88f29
- SHA256: e6a4b75d2dc96e13ae8eb925648525fba1f5855adebe441b75d16002e89741ff

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $D468, RESET $C000, IRQ $D466.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$01` to `$06` by controller. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 $FE84 looks at the third byte of the controller ports, `$08` to `$0B`. This finds a Four Score or a Famicom adapter for four players; it is no code. The compared rows of 20 bytes are places on the board.
