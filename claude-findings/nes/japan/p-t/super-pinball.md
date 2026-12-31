# Super Pinball (J)

Super Pinball (Japan).nes

- MD5: dddb92323579bd4677a40ca07116eab0
- SHA1: d1ee8b27eab750865bf252e53b5f9a72a08cfa05
- SHA256: bd34a56333bfb8ff1e5661ae7cac3cb4af46daf05624c9a5bf8b5170a2985d07

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C103, RESET $C100, IRQ $C106.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8510, bank 1 $95C9. Buttons in `$23`, `$24`, `$21`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
