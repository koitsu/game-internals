# Tetsuwan Atom (J)

Tetsuwan Atom (Japan).nes

- MD5: 518f820444223e528cfa1e4fb497539c
- SHA1: f9ad5428a6440344d01b13de5414a37683272227
- SHA256: 10f61e742212870b35814fd12c828d2b17743d558dda65635ecac68fd08510a0

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 75, 8x16K PRG, 16x8K CHR. NMI $E101, RESET $E0A5, IRQ $E253.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$1C` held, `$1E` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A with Select held uses a rocket (`$7E` is their number), an ordinary control. The list at bank 5 $8370 holds places in the stages, no buttons.
