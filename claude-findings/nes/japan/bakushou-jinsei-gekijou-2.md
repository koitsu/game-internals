# Bakushou!! Jinsei Gekijou 2 (J)

Bakushou!! Jinsei Gekijou 2 (Japan).nes

- MD5: 18e74dc1de08210e84d073c65e8539a7
- SHA1: 36ca74ebe01166f403df97934e8a9fdb70cc3442
- SHA256: 33c362c20980c3d9546ca13efec57e1327c5b18d66af91a7848174ec821aed45

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 33, 8x16K PRG, 32x8K CHR. NMI $E86C, RESET $E79D, IRQ $E924.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 4 $A119, bank 5 $8187. Buttons in `$030E`, `$0304`, `$0310`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
