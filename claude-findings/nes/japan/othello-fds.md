# Othello (J) (disk)

Othello (Japan) (DV 2).fds

- MD5: fced232e14f91e740794e106aef8e324
- SHA1: ad4217f2e2292e5dd56ffae804e86f49301c0f60
- SHA256: 9b5f7a6356d6f2d3acc682d51d44bfdbd02e9eb0e34b2c8080afacbc2c51d499

Othello (Japan) (DV 3, 5) (Disk Writer).fds

- MD5: 78e7560f0c34cd1e4d66e3bafa634192
- SHA1: 335d7571fbdf63f6daf2a731489b287da8642eea
- SHA256: a6084406c132cb3d4edc16b3c2d64d730f0a1c36f791a6a5d9da076f402b0102

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $C5AA, file 0 $D5EE. Buttons in `$06`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: DV 3, 5, Disk Writer

Famicom Disk System image, 1 side. No mapper.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Othello (Japan) (DV 2).fds`.
