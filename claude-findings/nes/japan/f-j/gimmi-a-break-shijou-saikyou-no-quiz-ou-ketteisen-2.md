# Gimmi a Break - Shijou Saikyou no Quiz Ou Ketteisen 2 (J)

Gimmi a Break - Shijou Saikyou no Quiz Ou Ketteisen 2 (Japan).nes

- MD5: e3874108d8c76fd9edacff800219ffbd
- SHA1: 903f55dcb6907f76348dcf9ced99d0ac8b73e186
- SHA256: d0eb41686e9296f05b67b67ef53aca765022c8c25a992b232ff2ca574e1ccb76

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C006, RESET $FFB0, IRQ $C003.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C808, bank 15 $C87B. Buttons in `$8A`, `$8D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The lists 00 01 04 02 08 03 (bank 4 $A18B) and 00 01 03 02 04 05 (bank 15 $F36C) are used to put players or quiz subjects in order, not to check buttons.
