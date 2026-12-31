# Bakushou!! Ai no Gekijou (J)

Bakushou!! Ai no Gekijou (Japan).nes

- MD5: 0bd03ab891e28cef28b66cdd7dbc731b
- SHA1: a342e6767d5f29e4533acfdd0ac0431b5185b00b
- SHA256: 0b55ca83c653668156de773b7b6ab5087ed70f218156cee0cd79dbc2100fb51c

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FD44, RESET $FC9D, IRQ $FF8D.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$27`/`$29` held, `$28`/`$2A` new, `$2B`/`$2C` both. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses are ordinary. Leftover: at the end of the title $C024 looks at A, B, Select and the microphone and stores `$C4`/`$C3`, but $F900 seems to overwrite this before it is used.
