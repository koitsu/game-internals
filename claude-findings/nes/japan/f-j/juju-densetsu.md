# JuJu Densetsu (J)

JuJu Densetsu (Japan).nes

- MD5: e561156e9109ee24157e46be25124bf9
- SHA1: 4d1169362af38bdfbe2bb6d0392ee763bc67eb3c
- SHA256: c992a268cea37f126327fa3be4b8fe871bd985545272348f40d6b88192396ae8

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $FBF5, RESET $F400, IRQ $FFF7.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 1 $8E6A, bank 1 $8F2A. Buttons in `$015A`, `$051B`, `$00`, `$0158`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen. 3:$9BA4 and the places after it look the buttons up in the table $9DB7, the list of ordinary actions.
