# Parasol Henbee (J)

Parasol Henbee (Japan).nes

- MD5: c63c3c4e4ec6c03f5adf649026e57be1
- SHA1: d6bec9b16fad0ad200abf766ea9b611a15b78a9b
- SHA256: f8c928ae59b96200d5862b85ab114beb6bc8ae75e292384ab85663186c2afc5b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E84C, RESET $E656, IRQ $E901.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E7B3. Buttons in `$3C`, `$36`, `$06`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
