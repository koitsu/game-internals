# Tanigawa Kouji no Shougi Shinan II (J)

Tanigawa Kouji no Shougi Shinan II (Japan).nes

- MD5: 8fce2ababd0be3eefc0b440a6c1a9d2c
- SHA1: bbaecad28b6dc1e8e8173cc95c6814afa796b06f
- SHA256: d9d6b0dee96454914373dcb5eb6dfb15569f06402b23f167d21c778d1c0e5374

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $8200, RESET $FFB0, IRQ $FFD3.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 0 $8BA7, bank 3 $AB3B. Held buttons in `$C5` (controller 1) and `$C6` (controller 2). `$C7` says which of the two is used at the moment, and `$C4` is only for reading.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Banks 0, 1, 3 and 4 each have the same small routines: one waits until the buttons are let go (bank 0 $8BC5), one gives back A or B ($8BCC) and one the direction ($8BED). The game asks for buttons only through them, and no list of buttons was found. The disk version of this game reads the controllers in the same way.
