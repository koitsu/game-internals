# Aoki Ookami to Shiroki Mejika - Genghis Khan (J)

Aoki Ookami to Shiroki Mejika - Genghis Khan (Japan).nes

- MD5: bf98b9850ebbae7330203eae2608422f
- SHA1: 6558695a40272bad9c8b9329c4b24aa5804f85b5
- SHA256: 3e2a834a1941e32ac6ad993441a7caaa06f45c8917abb874cff7d56ef76049ef

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C0D6, RESET $C000, IRQ $C140.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C604. Buttons in `$68`, `$69`, `$6E`, `$6F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
