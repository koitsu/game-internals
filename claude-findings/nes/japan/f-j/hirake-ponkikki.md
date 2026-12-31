# Hirake! Ponkikki (J)

Hirake! Ponkikki (Japan).nes

- MD5: 6aad386ae40c61f8a047e909bdef92b9
- SHA1: aca8cf0b797904396abfdd540b7a26f89229be45
- SHA256: a9c7caa88055c13ab6f145c4b51da954b7a4447beb21b029bc65961d1d692b0c

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 2x16K PRG, 4x8K CHR. NMI $8B86, RESET $FED2, IRQ $8C95.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8C54. Buttons in `$10`, `$24`, `$25`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
