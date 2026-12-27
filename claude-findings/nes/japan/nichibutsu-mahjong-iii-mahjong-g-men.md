# Nichibutsu Mahjong III - Mahjong G Men (J)

Nichibutsu Mahjong III - Mahjong G Men (Japan).nes

- MD5: 16ea702b4a9c9508d5fe68a15809e5ab
- SHA1: 40823964f0c9e3bbc5c5fa6095f2c31aab0be76f
- SHA256: 3a6d73ab90a9795b401896b831c447d8d93c910df42b438b841b3e6980dc777f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F793, RESET $FFD8, IRQ $E000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C041. Buttons in `$F5`, `$07A3`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
