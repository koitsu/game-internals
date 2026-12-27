# Dynamite Bowl (J)

Dynamite Bowl (Japan) (Rev 1).nes

- MD5: f5ce0475316fcecca92442bfbfa3aa79
- SHA1: ccb628a366e68a61fd26112c762554a8263f69b3
- SHA256: 2dc804b9b89a9ec35748eae109205fdccd485319ff73d7ecf7d62c9423f26f0d

Dynamite Bowl (Japan).nes

- MD5: e24a7d0ba7c1d70982cee1eb2d489770
- SHA1: e8420996ff89b930c8534c58e2f54c46bef13aaf
- SHA256: 4d62414bdac00f86b6ca4809ae3ef896f3a4003c1f39342217a9ce503b67341e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $9A00, RESET $9A04, IRQ $FFF9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $A110, bank 0 $A36B. Buttons in `$0404`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $9A00, RESET $9A04, IRQ $FFF9.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Dynamite Bowl (Japan) (Rev 1).nes`.
