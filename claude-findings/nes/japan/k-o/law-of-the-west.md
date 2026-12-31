# Law of the West (J)

Law of the West (Japan).nes

- MD5: fc432f78fb9fed2492d3b49c246d6311
- SHA1: 5eae10c12e85b92e26ba0a3191f1df62aa1fa4fa
- SHA256: 06693beec93e8ce74a9ebe03531781be772ad158107cfdcd94ec5ce08a91f94a

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $DB77, RESET $C100, IRQ $DCDD.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 6 $A6BC, bank 7 $CBCD. Buttons in `$F2`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

`$02A0` is the state of the buttons in the last frame. $DD7A: Start ends the demonstration when `$04F7` says that it runs. $EF63 and $EA0A are the pistol.
