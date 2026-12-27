# Moon Crystal (J)

Moon Crystal (Japan).nes

- MD5: 57f95b7133721ff32c5c5aaa10448f14
- SHA1: e2c69fcd38538ee38b7138a752936ec9fc827664
- SHA256: db3cf74d84b692c528761335563f7e8b02c8826f7d2e18adc4cb12bd6ffb8ab0

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $C159, RESET $E010, IRQ $F000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $D8F0. Buttons in `$17`, `$19`, `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
