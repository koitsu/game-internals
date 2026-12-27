# A Nightmare on Elm Street (U)

Nightmare on Elm Street, A (USA).nes

- MD5: 6e2bea2f28a368e36c30dad9486fbf4b
- SHA1: 8c8adbe6dfdd60ce914903feb49f2176ed67bab4
- SHA256: 7d441bd193d45216c4ca40b5b83c2ab05a4652ef0aa1061de631b17d626e2695

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FEB0, RESET $FFF0, IRQ $FEDC.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $82A1, bank 0 $8312. Buttons in `$E0`, `$E1`, `$E2`, `$E3`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
