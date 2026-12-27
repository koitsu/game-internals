# Oeka Kids - Anpanman no Hiragana Daisuki (J)

Oeka Kids - Anpanman no Hiragana Daisuki (Japan).nes

- MD5: a3bce9f8bec7acc54f065ef7df2b66d0
- SHA1: debefc777d49f099e3ccc7b6191ae665d1217abe
- SHA256: e8e5e63f592b7b59eda7d4bfe322a3a9860a3be97a0dfbcfeba728221fe69e21

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 96, 8x16K PRG, no CHR ROM. NMI $FFC8, RESET $F208, IRQ $FFC8.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $B382, bank 1 $B3F4. Buttons in `$2A`, `$2C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
