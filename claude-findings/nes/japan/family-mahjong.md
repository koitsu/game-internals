# Family Mahjong (J)

Family Mahjong (Japan) (Rev 1).nes

- MD5: d22dd9318aa261aea044361afb3a63e6
- SHA1: 9fd896c9e5389adff8f8e8c09fbb0f43d9debce6
- SHA256: 41ffca6fa1a6067ecd0ba9d1cf8938799f84b83b151dde679a65bd57c5210daf

Family Mahjong (Japan).nes

- MD5: 6bc7bad1757fd1aa75e788ae3641fd6a
- SHA1: e6cfe1ba4ba0a28fdebf410b896c199066d60a35
- SHA256: 2ef3c3e4f742b724c70564c0c19604fb1e0678b5d32984edda4fd3bd755b5cca

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $F75B, RESET $F610, IRQ $F610.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F898. Buttons in `$07`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $F75B, RESET $F610, IRQ $F610.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Family Mahjong (Japan) (Rev 1).nes`.
