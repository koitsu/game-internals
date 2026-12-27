# Faria - Fuuin no Tsurugi (J)

Faria - Fuuin no Tsurugi (Japan).nes

- MD5: 428e7c83f126c449ad19410272aa74ef
- SHA1: 5812a436b142528f8ece66adb42c32ed9eacd0d8
- SHA256: aebd819fdcac309f3bc220fd8973a422d6ebc4af23baa921b1a7cb44fe64ff99

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CF36, RESET $FFD0, IRQ $FFD0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CAA8. Buttons in `$F7`, `$2E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
