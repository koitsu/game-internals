# Family Boxing (J)

Family Boxing (Japan).nes

- MD5: 0cef020ab2041047d33328ac532b64ba
- SHA1: caeea521c53560bac88e4375da529fe297fc1fe8
- SHA256: 8800d57d348af3ac48d0d373718cd571e790618652b2fe5f509e0eaf8a8313c9

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 4x16K PRG, 8x8K CHR. NMI $C0C4, RESET $FFDA, IRQ $FFDA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $9E09, bank 1 $9E97. Buttons in `$0712`, `$0714`, `$071C`, `$071D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
