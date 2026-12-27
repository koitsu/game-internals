# Okkotoshi Puzzle - Tonjan! (J)

Okkotoshi Puzzle - Tonjan! (Japan).nes

- MD5: 49aa431cdf8c472d0ec60fc24778c8f5
- SHA1: 3a82e4e75db9939bd01fee94de6e3684f3603a45
- SHA256: c59e6dab427224c452321b22ff2da70e5f3696c71c4295c8063de243becc178a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C014, RESET $C000, IRQ $C013.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C179. Buttons in `$0180`, `$0188`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
