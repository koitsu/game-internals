# Playbox BASIC (J)

Playbox BASIC (Japan).nes

- MD5: 67529c437db68e4a49902a7b87adcf6c
- SHA1: 7abba2f7eb75b6906e2249b4d47a0042333dda21
- SHA256: 77548f0dd7916879f4502699ea96e5fc3a03884fbb634f4f01d58844f63791d2

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $00ED, RESET $C400, IRQ $FFF0.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $86DB, bank 0 $AF79. Buttons in `$0634`, `$09`, `$0A`, `$0B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bit 1 of $4016 is the cassette recorder. The program is nearly the same as [Family BASIC](../f-j/family-basic.md).
