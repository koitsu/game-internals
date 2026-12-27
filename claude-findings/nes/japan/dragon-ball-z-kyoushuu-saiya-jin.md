# Dragon Ball Z - Kyoushuu! Saiya Jin (J)

Dragon Ball Z - Kyoushuu! Saiya Jin (Japan) (Rev 1).nes

- MD5: 3acc03e7e56f9dc9b2458be60fac3024
- SHA1: f232c7acafc785a176968dc2749534a4a5dfbb6f
- SHA256: 55fee2fb27bb5e2fc7d549b9c65acb0b6bb68876eb91622b5f4e2a42d7186dae

Dragon Ball Z - Kyoushuu! Saiya Jin (Japan).nes

- MD5: ecd08e122bc7f61519f2cfd52aa9bc2b
- SHA1: aa8fba68f1ca8cd8015677e9dd12f06f17a1ba7a
- SHA256: 02ef93c157c226101bf0790639845bdfa8173df894e095e687f396bbddf583ce

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 159, 16x16K PRG, 32x8K CHR. NMI $C43B, RESET $C3BB, IRQ $C4E7.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $CA27. Buttons in `$3C`, `$3D`, `$3B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 159, 16x16K PRG, 32x8K CHR. NMI $C437, RESET $C3B5, IRQ $C4E3.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Dragon Ball Z - Kyoushuu! Saiya Jin (Japan) (Rev 1).nes`.
