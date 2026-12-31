# Okkotoshi Puzzle - Tonjan! (J)

Okkotoshi Puzzle - Tonjan! (Japan).nes

- MD5: 49aa431cdf8c472d0ec60fc24778c8f5
- SHA1: 3a82e4e75db9939bd01fee94de6e3684f3603a45
- SHA256: c59e6dab427224c452321b22ff2da70e5f3696c71c4295c8063de243becc178a

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C014, RESET $C000, IRQ $C013.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C179. Buttons in `$0180`, `$0188`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
