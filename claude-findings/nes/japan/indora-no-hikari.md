# Indora no Hikari (J)

Indora no Hikari (Japan).nes

- MD5: f2a6b638568a5ac9c04234fd0a29abb0
- SHA1: 1443d06c971780d8d83de57fa4cf465049f929b5
- SHA256: 02cde52d1c80ea32177e4f04805b92f27686b08d7e6263197d01a3b66670d64b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C0E0, RESET $C000, IRQ $C65E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C698. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
