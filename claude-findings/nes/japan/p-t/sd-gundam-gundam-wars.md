# SD Gundam - Gundam Wars (J)

SD Gundam - Gundam Wars (Japan) (Datach).nes

- MD5: 3baf3e821940b9d8c02068ffecb01299
- SHA1: 63d2cf284cb17060616850e45404ba76bb175526
- SHA256: db7b5863a551363245c0df770169e48180dcbd7cd908f8208c43b96b7c71e3ce

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 157, 16x16K PRG, no CHR ROM. NMI $D218, RESET $C001, IRQ $D3FE.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $D7C8. Buttons in `$40`, `$41`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
