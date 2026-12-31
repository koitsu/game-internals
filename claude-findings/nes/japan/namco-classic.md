# Namco Classic (J)

Namco Classic (Japan).nes

- MD5: f6a4bc41da9e9a993c4c355b4f5786f5
- SHA1: 7f7bb2538747e26d22006774a08577f0699000d0
- SHA256: 01b84c20bc935d3d100ca0ba25ad7ab7c9945255669d6f3a0c4dda46c6cd8c1a

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 19, 16x16K PRG, 32x8K CHR. NMI $FCA6, RESET $F3FD, IRQ $FFC5.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$16`/`$18` held, `$17` before. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

One combination is special: on the course A + B held and Select pressed ($E51F) puts $CB in `$3B`, and the round begins anew with cleared scores ($F6FB, bank 14 $994F). In which kind of play it works was not checked.
