# Gyromite (World)

Gyromite (World).nes

- MD5: e647df960c5f62456963f012a92ebe88
- SHA1: 78393a45cd01c8c014fe77f1648dfcca17fe2b51
- SHA256: 8cbc4f06d35722bb5f6c69753b5557ffe7d041dd55663f886420aae3846c8c29

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8079, RESET $8000, IRQ $8000.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $AF59. Buttons in `$16`, `$07F6`, `$07F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. They are menus, starting and pausing.
