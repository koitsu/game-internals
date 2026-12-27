# Lasalle Ishii no Child's Quest (J)

Lasalle Ishii no Child's Quest (Japan).nes

- MD5: d2c082009d43bc465b93591cf1d64d27
- SHA1: 2e871f949a2b4bdf18125265c966728094ab433e
- SHA256: b7f8ac2332d787385e1651fc03ad8d858be2491505bf8be5ab5c379cd1ab97fb

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $FDA9, RESET $FD42, IRQ $FD42.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E393. Buttons in `$42`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
