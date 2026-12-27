# Raid on Bungeling Bay (J)

Raid on Bungeling Bay (Japan) (En) (Rev 1).nes

- MD5: ca5c59737a013b3c47cc9b69723b99cd
- SHA1: 907c1b544a43b9d60922c60e0cd3ff4a2a5ca57a
- SHA256: 46e976cc2d166906dfc796b2f3557de3552f84f054061c80ea74a1df63fd2ec1

Raid on Bungeling Bay (Japan).nes

- MD5: 695802ea22d071d78f256a86aa655cf4
- SHA1: c1fa214b668bc9f3a30af0797291a26a8a8b3f96
- SHA256: 9d0a7db675ed190986570f3f6f1baa1d053aef291e32c0339f0feb16bf314dc4

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C04C, RESET $C000, IRQ $C2C4.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C1A5, bank 0 $C8BB. Buttons in `$51`, `$CB`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C04C, RESET $C000, IRQ $C2C0.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Raid on Bungeling Bay (Japan) (En) (Rev 1).nes`.
