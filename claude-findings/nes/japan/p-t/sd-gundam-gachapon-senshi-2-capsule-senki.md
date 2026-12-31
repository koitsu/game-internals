# SD Gundam - Gachapon Senshi 2 - Capsule Senki (J)

SD Gundam - Gachapon Senshi 2 - Capsule Senki (Japan).nes

- MD5: 166b069427bbc75f41a42c0330c1f1de
- SHA1: 30c8796dfe781c937f9512450989c4d4fe3f1bb7
- SHA256: 9b1a2a12a79a136a0cc3feb7bccec3b9ba2e43b618806cb4aacf9673d36e05e7

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FC6E, RESET $F9C1, IRQ $F8DE.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $EE95. Buttons in `$99`, `$18`, `$96`, `$98`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A + B together are tested at bank 5 `$8B21` and bank 7 `$CC7D`; both are moves in a battle. The place at bank 6 `$B6D8` that the script had pointed out uses `$18` as a number in a calculation there, not as buttons.
