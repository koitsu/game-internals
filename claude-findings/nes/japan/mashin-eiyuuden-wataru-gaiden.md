# Mashin Eiyuuden Wataru Gaiden (J)

Mashin Eiyuuden Wataru Gaiden (Japan).nes

- MD5: 8feccfd599e87dcbeac878ae65b7816b
- SHA1: 7284a87e3c8145ed8bdfaf9850996afa09deb037
- SHA256: aaa4e2d6acc6c81f7af74b0a02c673cd2291b8726152b6035b70945748b4652b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $FFD0, IRQ $C006.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C382. Buttons in `$B0`, `$B1`, `$B2`, `$B3`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
