# Sangokushi II (J)

Sangokushi II (Japan) (Rev 1).nes

- MD5: bfbaf67a0514cfc4003251cf73cc72d8
- SHA1: 3c416f68398616c24627297921ce5583485c561f
- SHA256: 5c6221dae58de508bb05b7180feee12297936705f4a52f53194e35f2b1faa784

Sangokushi II (Japan).nes

- MD5: a2cf90e39ca8c9a2a6df8f59570759a5
- SHA1: c1e3328850d6d5d5fa516449a5b92dce4b44224f
- SHA256: 016e3922595c54298e539de70bdef4c3c6095aca5f88304d3c71ceae40f6e9a2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 5, 16x16K PRG, 32x8K CHR. NMI $F62D, RESET $F500, IRQ $FF06.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $F98C. Buttons in `$A6`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 5, 16x16K PRG, 32x8K CHR. NMI $F62D, RESET $F500, IRQ $FF06.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Sangokushi II (Japan) (Rev 1).nes`.
