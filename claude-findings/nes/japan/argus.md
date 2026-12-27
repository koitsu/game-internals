# Argus (J)

Argus (Japan).nes

- MD5: 851e8614b1e79124647e5f9cf59dc38f
- SHA1: 05d261fc834e348086fc3ce109404baf8dedf5a0
- SHA256: c4174587a4598e0216d83e702e75ef82703018c6c6c24729169c77c88ed081ae

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 87, 2x16K PRG, 2x8K CHR. NMI $82DE, RESET $8000, IRQ $837C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $87EC. Buttons in `$75`, `$77`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
