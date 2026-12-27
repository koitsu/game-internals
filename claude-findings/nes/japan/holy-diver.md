# Holy Diver (J)

Holy Diver (Japan).nes

- MD5: 975a4d99639579074efaa812acfdc486
- SHA1: 6c08b7994ffb7e3a182adc9b21b5ad8bde30f05a
- SHA256: 8922e61b7b5f5c62a56c5a03d473bd4342ba91ffb09130e42826e91b178b2e04

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 78, 8x16K PRG, 16x8K CHR. NMI $C067, RESET $C000, IRQ $C0CB.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C197. Buttons in `$42`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
