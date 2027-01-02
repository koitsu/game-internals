# Wheel of Fortune Featuring Vanna White (U)

Wheel of Fortune Featuring Vanna White (USA).nes

- MD5: 9345303fd1d3491d2eb6b944f2a66bae
- SHA1: 0b95d37d4cf40d5cb55ac989671715abd058e0a5
- SHA256: 13d81578cc8efdac6bc8d8a3c08607503c1e7a0db41c1a67ee2f51470892b782

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $8472, RESET $FF95, IRQ $FFA4.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 6 $B0FE. The routine looks for the adapter for four players ($B138). Buttons of the four controllers in `$060B` to `$060E`, those of the time before in `$0610` to `$0613`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Correction: Reset (bank 6 $8000) clears the whole memory, so nothing is kept after Reset, as we wrote here before.

- Bank 6 $B064 looks for the first button out of a list and is used in 11 places: the menus, the letters, the wheel. It can only find one button, never a combination.
- Bank 6 $84F3: Start ends the demo. Bank 6 $86FB, $942E, $99F4 and $9A4B: any of the four controllers goes on.
