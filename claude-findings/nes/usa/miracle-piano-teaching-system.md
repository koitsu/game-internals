# The Miracle Piano Teaching System (U)

Miracle Piano Teaching System, The (USA).nes

- MD5: cfed80e296c25f4421a7651b822dbe35
- SHA1: 0d0cf1cd850416fbd2986a00c8344b82cad62eb1
- SHA256: b1aba746cb4e028a242f40ddf1935362e64aaa7d0a58c555d79b0c078e78283e

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, 8x8K CHR. NMI $C003, RESET $C000, IRQ $C006.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$1A` controller 1 (through the cable of the piano, `$3A` is the piano). Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A + B on the first page (bank 13 $8FA7) calls $92A2, which writes the values $00 and $6E to `$7FF1` and `$7FF2`; it is taken for a setting of the piano. A + B + Select + Start leaves a piece (bank 15 $EAB5).
