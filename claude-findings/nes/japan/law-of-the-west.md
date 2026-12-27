# Law of the West (J)

Law of the West (Japan).nes

- MD5: fc432f78fb9fed2492d3b49c246d6311
- SHA1: 5eae10c12e85b92e26ba0a3191f1df62aa1fa4fa
- SHA256: 06693beec93e8ce74a9ebe03531781be772ad158107cfdcd94ec5ce08a91f94a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $DB77, RESET $C100, IRQ $DCDD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 6 $A6BC, bank 7 $CBCD. Buttons in `$F2`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
