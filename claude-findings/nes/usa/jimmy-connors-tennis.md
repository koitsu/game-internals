# Jimmy Connors Tennis (U)

Jimmy Connors Tennis (USA).nes

- MD5: dbdcf9b09f99dc2c76cb2410ea25f031
- SHA1: 67367a2ff2ef2e19e62494bc4c614498a3802d1c
- SHA256: 7119e93917137e953ebb4b246350eb3d246b3b1959c96636ccf50fc6eeff6053

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C100, RESET $FEE1, IRQ $FF58.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C1B2. Buttons in `$0281`, `$0282`, `$0283`, `$0284`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
