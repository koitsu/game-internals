# Family BASIC V3 (J)

Family BASIC V3 (Japan).nes

- MD5: 0cc06af39cb084885c34233b1b93b975
- SHA1: 04a2ad94ff02aab2135557c70900071eff41be82
- SHA256: 3ef89038057ad63bb6ab31e0e764d8d30062a4565b3ad8269680e064786e22bd

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $00ED, RESET $80BA, IRQ $80BA.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $884F, bank 0 $B971. Buttons in `$0634`, `$63`, `$24`, `$6F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bit 1 of $4016, which looks like a hidden input, is the cassette recorder. The game is used with the keyboard; what can be typed was not searched for hidden commands.
