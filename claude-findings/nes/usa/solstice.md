# Solstice - The Quest for the Staff of Demnos (U)

Solstice - The Quest for the Staff of Demnos (USA).nes

- MD5: 1a9dad0fa3322ebe4d36cfd4dfcf4516
- SHA1: 0bd88ae9bcbc21a08899fd37448acf3d49bb08a7
- SHA256: 196cecba168f0b03f9353827e9ffe2b20ace4dcef4d9fd562fa794ea3d71e145

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 7, 8x16K PRG, CHR RAM. NMI $07FD, RESET $FE00, IRQ $FE26

Status: **from code, not yet run.**

Pad routine: bank 0 $B819. Held $0A, copy $0B. Controller 1 only.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Result: no secret codes found

Every button check found does an ordinary job. There is no button list, no odd combination and no second-controller read.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $BBAF | Start | ends the demo |
| $BF3A, $BF44 | A, B, Select or Start | skips a screen |
| $BDEF, $BF8A | Start | skips a screen |
| $8C4D | D-pad, A | cursor on the choice screen |
| $8AF9 | Start | waits while paused |
