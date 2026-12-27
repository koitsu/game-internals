# Ghostbusters (J)

Ghostbusters (Japan).nes

- MD5: 8df3f80439b82915d8ce7cba09464c31
- SHA1: 96d13eff3f1700636c1284afe1e7de0cfc9b33ce
- SHA256: 23b5922f4482de4d73bc153f44e13000f6a45c4b455afcdb9f5a49b4edac3e21

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8261, RESET $B0DE, IRQ $82FA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $DCFD. Buttons in `$2C`, `$30`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
