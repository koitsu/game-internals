# Zippy Race (J)

Zippy Race (Japan).nes

- MD5: 919d050851fcab93143844a287b8bb4c
- SHA1: ed7fe2ed7b722f6e5d4fc2330ff57d213302b1f8
- SHA256: 025ccab9a6bbdb653eb46a314ef01fda5f88abb646d7297f882011c733d5d489

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $855F, RESET $8000, IRQ $85DD.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C460. Buttons in `$83`, `$84`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
