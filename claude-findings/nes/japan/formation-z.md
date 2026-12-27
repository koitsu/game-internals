# Formation Z (J)

Formation Z (Japan) (Rev 1).nes

- MD5: 247b41d871c8c120f087f3f38b95a2d2
- SHA1: d7b6d381c1fb56cb5a5e737a698d1eee86492b8f
- SHA256: 9746e4e0ff732ff636b82f5942f27a8e3c0b2de60f7f12d2a0c8cfea6d74bf4e

Formation Z (Japan).nes

- MD5: d23c622b3f9ceaa67d838208f9492e2e
- SHA1: 32337d6fef0450c4bd0022daf5be7111bb810ed7
- SHA256: f7344873455cb9d44a05930e451ef9dd5fbae45752270325637577679ce43157

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $8D97, RESET $8000, IRQ $8DF9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C387. Buttons in `$F0`, `$F2`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $8D99, RESET $8000, IRQ $8DFB.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Formation Z (Japan) (Rev 1).nes`.
