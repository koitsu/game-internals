# Matsumoto Tooru no Kabushiki Hisshou Gaku - Part II (J)

Matsumoto Tooru no Kabushiki Hisshou Gaku - Part II (Japan).nes

- MD5: 3370f0ea0a12655b62bde91ae91b7186
- SHA1: 7894978dc582cd0d4cd181ebf854ff700cd4e11c
- SHA256: 9f52d930a5380659a450fe2d0e421069f8b5fc7f2f4c522721e49d9e58e4f58a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C2E9, RESET $FFDA, IRQ $FFDA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C57A. Buttons in `$F9`, `$F8`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
