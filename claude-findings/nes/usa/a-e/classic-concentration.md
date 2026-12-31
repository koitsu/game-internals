# Classic Concentration (U)

Classic Concentration (USA).nes

- MD5: f810221f37ff3186806dc872495a83d6
- SHA1: 2cf2270d0a68b449bb61e2f6500a7357bc804b83
- SHA256: 37f6292f579356df4fd32a86bb7c755202da3febb66572c466e22bd925f58042

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C85D, RESET $C854, IRQ $C85C.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$3C`/`$3D` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

About half of the places that use the buttons were read; all are ordinary. When Left and Right arrive together, the other bits are taken as the number of a square ($C0FB, $E281). That looks made for a special controller; a normal one cannot send it.
