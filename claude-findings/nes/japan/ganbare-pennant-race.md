# Ganbare Pennant Race! (J)

Ganbare Pennant Race! (Japan).nes

- MD5: 66f43d8217cabeb57464940cf70d79a4
- SHA1: fdc0ae3e2a75710322dfe9a4f10eb52a7f70a5dd
- SHA256: 841be6fd8295e9a303a093f5fde347763304262f73dc16083a4f4423307ecba8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 22, 8x16K PRG, 16x8K CHR. NMI $CEAC, RESET $CE4D, IRQ $CF37.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 4 $AE72. Buttons in `$F2`, `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
