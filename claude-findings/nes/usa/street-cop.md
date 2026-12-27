# Street Cop (U)

Street Cop (USA).nes

- MD5: 88e4d9b33d5b44e08a2b3e707edd32ee
- SHA1: 303e9117532fa10bcf35fe63f59ef6a0d5568ebf
- SHA256: 93885152854a7b2904bdb6d179f665f6e731f0ee83f70479b92011a7635ef41c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F942, RESET $FFD3, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F2AF. Buttons in `$0325`, `$0323`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
