# Space Hunter (J)

Space Hunter (Japan).nes

- MD5: cce5c035b1b1e487004e83f41d510475
- SHA1: 3e33b5eb0e6982a6245600340dfaeb1cfa3758aa
- SHA256: 537c20ef7f4a8ba3dd00b6b5f92956bc4fc6b9524577af5a259893a822840f75

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $81A2, RESET $8000, IRQ $8761.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $811C. Buttons in `$1C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
