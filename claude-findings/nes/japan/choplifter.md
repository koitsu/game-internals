# Choplifter (J)

Choplifter (Japan) (En) (Rev 1).nes

- MD5: 83d2badc78560db5e62e3c2f857ee551
- SHA1: 1589f4e46791a330a65c953ca15228145e24216d
- SHA256: 954f10e87ce3877c069bab48e57eda6a474e51a22bfd35ccc926cf490a121de1

Choplifter (Japan) (En).nes

- MD5: 647b93ea9fd5bb145e927a2c97b9ca10
- SHA1: 2eada6c565244167abdee336e5a13b4527bb2e26
- SHA256: 6203bca9cee2fc2aae51f4479097572b0be706db38e79a97a4509289b41333f5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 87, 2x16K PRG, 2x8K CHR. NMI $8971, RESET $8000, IRQ $8C02.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8652. Buttons in `$D7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: En

Mapper 87, 2x16K PRG, 2x8K CHR. NMI $8971, RESET $8000, IRQ $8C02.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Choplifter (Japan) (En) (Rev 1).nes`.
