# Bases Loaded (U)

Bases Loaded (USA) (Rev 1).nes

- MD5: 43cbb22cd149127c492f64ef0c9b0e76
- SHA1: 068dcc64f3c14a1a943e1d1a15d5864cd4d10bcb
- SHA256: 046b29cc0e7aa890157ba19552e20f9e61c490f7baa9841bbe09c04375c890c7

Bases Loaded (USA) (Rev 2).nes

- MD5: a9ee23aeca85821b5d584576aac76a47
- SHA1: 6ffa509e2fba4614bbe207f9dd9407d5d722d983
- SHA256: b2c3fb5d6674fdf8b8b24112a9995198ba2c845b96e7f5624dfc9aae493831d4

Bases Loaded (USA).nes

- MD5: d14306767d8309e7201dc08c11a0759d
- SHA1: 52527818d1239217b7f9e2be49f10ccb3b08dfc6
- SHA256: f62ab51f662bf5f30a00785b207c73c69379299f97d0bbd22e8ab9d5ba2c73e8

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, 8x8K CHR. NMI $8359, RESET $FFB0, IRQ $83A6.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$26`/`$28` held, `$27`/`$29` previous, `$06C1`/`$06C2` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses are ordinary. Leftovers with no caller: controller 2 sets the numbers `$0550`/`$054F` (bank 6 $9DF1), and Select steps `$07FF` (bank 4 $839C).
