# Best Keiba - Derby Stallion (J)

Best Keiba - Derby Stallion (Japan) (Rev 1).nes

- MD5: 38e7d92b22f9fe2c9c08fd1e5822f864
- SHA1: 0c515dd1e6b806d560f48556f7be411db7582d92
- SHA256: c90f56bff458ae510b7838cb31adb99429a248c423025a7d8782e9090e93005e

Best Keiba - Derby Stallion (Japan).nes

- MD5: 1fef8285af23ec68673d0706fcc6109f
- SHA1: 2a509dafc06037ab0eccd7e8c06e1094c7151837
- SHA256: 3c0cc6d1f9107d2acf2dcb5b1f3ede054bed49c366bbb91aed6d640afc3aeda8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $8000, RESET $FFC0, IRQ $8003.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8070, bank 1 $AC9A. Buttons in `$2C`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $8000, RESET $FFC0, IRQ $8003.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Best Keiba - Derby Stallion (Japan) (Rev 1).nes`.
