# Ninja-kun - Majou no Bouken (J)

Ninja-kun - Majou no Bouken (Japan) (Rev 1).nes

- MD5: 3d16c8ff5e7d009b0c5be1af7de0c1e7
- SHA1: 5b54b60c7632e6b4e1a96b09b44203031a219ab3
- SHA256: 6c37ecd92a5a018f10b3ac599888d194898e7048b108bb628e81cb0e0c2de392

Ninja-kun - Majou no Bouken (Japan).nes

- MD5: 8ec903043625acee58fea84ed24d20da
- SHA1: 3c619666d6e6f03946acab72f4feaf5fe6335ed8
- SHA256: 59dd04ad2f4d6a8e9963c5cb990dfa84b5faece2ec32cd562769509bb47c8c04

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $872E, RESET $8000, IRQ $87E6.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C503. Buttons in `$50`, `$94`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $872E, RESET $8000, IRQ $87E6.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Ninja-kun - Majou no Bouken (Japan) (Rev 1).nes`.
