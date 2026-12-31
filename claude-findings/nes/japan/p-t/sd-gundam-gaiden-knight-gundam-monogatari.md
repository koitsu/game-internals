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

### A flicker from the microphone

This is only a small thing. In one place of the game, noise in the **microphone** of controller 2 makes a colour on the screen flicker. Where this place is was not found out; the game calls it map 3B (59).

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 159, 16x16K PRG, 16x8K CHR. NMI $D060, RESET $CA00, IRQ $D2A4.

Status: **read in the code.** Nothing was run.

Pad routine: the controllers are read at bank 15 $CE3D. Buttons in `$2C`, `$2F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 12 $B918-$B949: when the map number is 3B, `$EC` (noise) or bit 3 of `$C0` makes the game put one of two colours from $B95D in `$05ED`, in turn.
- The word that the script found is the mark of the save RAM.
