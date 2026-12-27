# World Super Tennis (J)

World Super Tennis (Japan).nes

- MD5: 44022b2e6740375d184f10d46ee9a08f
- SHA1: a800ee6a631405f1391f7fca02a4d60048be87bd
- SHA256: cd97634517ea55af5b9148e5ba5aa5ebd5d517333484ec9d281d3aa625882269

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F99C, RESET $FFD0, IRQ $FA69.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $BADA, bank 7 $FADA. Buttons in `$27`, `$2B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
