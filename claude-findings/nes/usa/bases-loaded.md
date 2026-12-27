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

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, 8x8K CHR. NMI $8359, RESET $FFB0, IRQ $83A6.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9D13. Buttons in `$28`, `$2A`, `$0559`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: Rev 2

Mapper 1, 16x16K PRG, 8x8K CHR. NMI $8359, RESET $FFB0, IRQ $83A6.

The scan gives the same result as for the first ROM.

### Version: first release

Mapper 1, 16x16K PRG, 8x8K CHR. NMI $8354, RESET $FFB0, IRQ $83A1.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Bases Loaded (USA) (Rev 1).nes`.
