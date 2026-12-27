# Maharaja (J)

Maharaja (Japan).nes

- MD5: f671afa642a6e90388858169981a9547
- SHA1: 0343d1dc5312babf863dfb5ac372d5f504099e0b
- SHA256: 667d6816d8f9b92453a879086a38c32790d2a119da38d3f0be90ddb2a535a2b1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 68, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $C000, IRQ $C006.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F834. Buttons in `$07`, `$0378`, `$0376`, `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
