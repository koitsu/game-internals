# Perfect Bowling (J)

Perfect Bowling (Japan).nes

- MD5: 7cb786c0e88b4895483fb69fda780af5
- SHA1: 663333337b5a7da57a26e274a40b8f51dbe06ca8
- SHA256: e0f4bcaa0756da220ef752b5b17b74e4ef257be18e4d325b3f6f6c3a13244abe

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $F2C2, RESET $F281, IRQ $F312.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$06` held, `$07` before, `$0C` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison at bank 6 $9B6F looks for BOWLING ver 1.0 in RAM: if it is missing, the table of the best players is reset. So the table survives a reset.
