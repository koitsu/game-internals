# SD Gundam - Gachapon Senshi 2 - Capsule Senki (J)

SD Gundam - Gachapon Senshi 2 - Capsule Senki (Japan).nes

- MD5: 166b069427bbc75f41a42c0330c1f1de
- SHA1: 30c8796dfe781c937f9512450989c4d4fe3f1bb7
- SHA256: 9b1a2a12a79a136a0cc3feb7bccec3b9ba2e43b618806cb4aacf9673d36e05e7

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FC6E, RESET $F9C1, IRQ $F8DE.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 7 $EE95. Held buttons in `$98` (controller 1) and `$9A` (controller 2), new ones in `$99` and `$9B`. `$96` and `$97` are the copies for the player whose turn it is; `$18` is not a button variable.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

A + B together are tested at bank 5 `$8B21` and bank 7 `$CC7D`; both are moves in a battle. The place at bank 6 `$B6D8` that the script had pointed out uses `$18` as a number in a calculation there, not as buttons.

- Bank 7 $CC89: Select does the same as A + B in a battle.
- Bank 7 $D419: a page that waits for Start, or goes on by itself.
- Bank 5 $A0C2 to $AC7C: the menus; both controllers work there.
- Bank 7 $CFD2 lets only Start and Select through when the computer plays that side.
