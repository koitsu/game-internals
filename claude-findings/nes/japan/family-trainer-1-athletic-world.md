# Family Trainer 1 - Athletic World (J)

Family Trainer 1 - Athletic World (Japan) (Rev 1).nes

- MD5: 52e6873ab2f7533926a1be42daf2c74f
- SHA1: f4782ccae2ede24b52fc7ed5e656f3429a8737e5
- SHA256: a3d6138bb3ee62ed14b96f5f17d379a7dcd403064b5c1804d172371dca455a3c

Family Trainer 1 - Athletic World (Japan).nes

- MD5: 7c7e25a5946da85a8a5eec2de0a13b9e
- SHA1: 7aa03d98e25ecdb3321c8b4acf4565ee60f0ca3c
- SHA256: 4a2d60f661dbb71b41a7677c7c4e18474fb2d8f73ea9750f195cfbf7d56277bc

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $FB43, RESET $F9C8, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $802D. Buttons in `$0315`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $FB43, RESET $F9C8, IRQ $FFF0.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Family Trainer 1 - Athletic World (Japan) (Rev 1).nes`.
