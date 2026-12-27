# Namco Prism Zone - Dream Master (J)

Namco Prism Zone - Dream Master (Japan).nes

- MD5: 7c3fcf66917c7e176407a7c29a4f7a62
- SHA1: 5f69472c3685bdabcb0d03b5d00d75edc599098b
- SHA256: 5bf59802a549a781fc47f9d4b95b2cceed2b5c06122583b3ad5e9c9e528bcd38

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 210, 16x16K PRG, 32x8K CHR. NMI $E810, RESET $FF89, IRQ $E88B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $E76B, bank 15 $E89C. Buttons in `$18`, `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
