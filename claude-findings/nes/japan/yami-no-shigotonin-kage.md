# Yami no Shigotonin Kage (J)

Yami no Shigotonin Kage (Japan).nes

- MD5: 00329e6e52fdf973cee893ab2178f967
- SHA1: 49015e62cf5234a61c9a4654ff0ed7213427fe6d
- SHA256: 883372fc105e0d605eb960ad4ce0b27e9752e6a3b1b9e86498a6e5d2ba541738

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E12F, RESET $E000, IRQ $E3CF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FA10, bank 7 $FA85. Buttons in `$90`, `$91`, `$92`, `$93`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
