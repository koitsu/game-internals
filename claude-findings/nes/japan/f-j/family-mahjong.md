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

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $F75B, RESET $F610, IRQ $F610.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F898. Buttons in `$07`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

A script looked at all uses of the button variables; a person read the first 24 or so and the unusual ones. They are ordinary: menus, movement, pause or leaving a screen.
