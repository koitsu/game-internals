# Image Fight (J)

Image Fight (Japan).nes

- MD5: 36409afe0f57ad080e43d780f9582cce
- SHA1: cdfda8e5f8aa6fd147b239fbf805043b56ccd482
- SHA256: 9a3c53907bc6939c347d8efeffd5f7833356c49440f88dbcc04d6d256ccf9aed

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 32, 8x16K PRG, 16x8K CHR. NMI $FE00, RESET $FFA0, IRQ $FF79.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F464. Buttons in `$17`, `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
