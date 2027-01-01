# Jimmy Connors Tennis (U)

Jimmy Connors Tennis (USA).nes

- MD5: dbdcf9b09f99dc2c76cb2410ea25f031
- SHA1: 67367a2ff2ef2e19e62494bc4c614498a3802d1c
- SHA256: 7119e93917137e953ebb4b246350eb3d246b3b1959c96636ccf50fc6eeff6053

## Secrets

None found. The button tests of the whole game were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C100, RESET $FEE1, IRQ $FF58.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line. Nothing was run.

Pad routine: the controllers are read at bank 7 $C1B2. Buttons in `$26`, `$27`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison that the script found belongs to the fading of the colours, not to a name.

### Read in the code

The pad routine keeps the buttons in `$26` and `$27` (held) and `$0281` to `$0286` (changes). The program tests only `$26` and `$27`: through the waiting routines $F3D0 to $F437 (any of the wanted buttons is enough) and through lists of button and routine ($F1A9; lists at $CCEA, $EAE4, $ED14 and $C6EB). All entries are single buttons or a choice of two.
