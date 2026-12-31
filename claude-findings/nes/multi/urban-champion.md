# Urban Champion (World)

Urban Champion (World).nes

- MD5: 7596031514fad25169f834cd803c7e71
- SHA1: d130cb806b16094edd0ea93d3c418f5ac77eba6e
- SHA256: 240289e9eee2bf757492da5319c1395ca68d0d3cec186767d62a5013812d2591

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $CA91, RESET $CA00, IRQ $CA00.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $CD04. Buttons in `$00`, `$16`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. They are menus, starting and pausing.
