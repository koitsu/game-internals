# Zoids Mokushiroku (J)

Zoids Mokushiroku (Japan).nes

- MD5: 66f1c0f29eb59d2a8d445769cc673579
- SHA1: cf992e9ae408e1cf4048d3df086fcb09963265e9
- SHA256: 3076fe1f35c859918c7b1917ffdaedaac738540bcff303ac6e511e2397e30868

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E9CF, RESET $FE00, IRQ $F491.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FA6A. Buttons in `$06`, `$1A`, `$1B`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
