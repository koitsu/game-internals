# Magical Taruruuto-kun - Fantastic World!! (J)

Magical Taruruuto-kun - Fantastic World!! (Japan).nes

- MD5: fef4474f2cdf8a07053970c189fb2784
- SHA1: e1966d19f9c5543f5b3516ca3ac39b0f6e9c70c2
- SHA256: fff03cf3d849dfd4533318ce5d5696b59e4527d0866f30debcea76ce3d2934aa

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 159, 8x16K PRG, 16x8K CHR. NMI $D99F, RESET $D2E8, IRQ $DB86.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D7C0. Buttons in `$2A`, `$2D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
