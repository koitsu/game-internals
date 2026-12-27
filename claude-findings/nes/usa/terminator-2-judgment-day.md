# Terminator 2 - Judgment Day (U)

Terminator 2 - Judgment Day (USA).nes

- MD5: fffb3cd054b16fcf452a25fecf8d73a8
- SHA1: 77a704066e10a336475d072f4788638f946985b4
- SHA256: a2f813d566ddfbb773a479703b6eebcb13a6e228f878fefedf7f85ea5e87ecec

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C0C0, RESET $FF8B, IRQ $C1FB.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D468. Buttons in `$A3`, `$80`, `$7F`, `$C6`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
