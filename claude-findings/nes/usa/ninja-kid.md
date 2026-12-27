# Ninja Kid (U)

Ninja Kid (USA).nes

- MD5: f6f5845f82a478356f8b2f5cc0079a93
- SHA1: c5919d7f0e3bb097fe9bced8dcd1e1c5e84e0456
- SHA256: 6da3ff099321fd2552c3940b60d179c0e545a917279864629792b962dcc5c246

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8537, RESET $800A, IRQ $8549.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $EC38. Buttons in `$EB`, `$ED`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
