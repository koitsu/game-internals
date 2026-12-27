# SD Gundam Gaiden - Knight Gundam Monogatari (J)

SD Gundam Gaiden - Knight Gundam Monogatari (Japan) (Rev 1).nes

- MD5: 85ce39e730dca38d9b630e700e868e32
- SHA1: f78eac5960dfb298ce7df4b8ebb4c80d2aed7d41
- SHA256: 4cad3c9b8b56597dd093094b08ee30a834d7392de50f4585e7f3d0da05bd01ff

SD Gundam Gaiden - Knight Gundam Monogatari (Japan).nes

- MD5: de1b17031ae81503969f4db2b53251b6
- SHA1: 5f500b11f4b57f6a7ad76d941cd65a47eba900a4
- SHA256: 7323fc708fb1b51754d6af110a5622a8c68a174dc9ebe0a70ea58815fb23d355

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 159, 16x16K PRG, 16x8K CHR. NMI $D060, RESET $CA00, IRQ $D2A4.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $CE3D. Buttons in `$2C`, `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 159, 16x16K PRG, 16x8K CHR. NMI $D060, RESET $CA00, IRQ $D2A4.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `SD Gundam Gaiden - Knight Gundam Monogatari (Japan) (Rev 1).nes`.
