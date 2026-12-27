# WWF WrestleMania (U)

WWF WrestleMania (USA).nes

- MD5: 4f6fed18c97cf3047f93cb6e10eb2273
- SHA1: 7207a12b3121d6eb1d60415886316831aa3e13cb
- SHA256: 0d294769d55984684f8fe3299f47b7f4da8667b1dabb94ab8e4c620750bf7f87

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $F1B6, RESET $FF22, IRQ $F1B6.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8159. Buttons in `$0D`, `$0E`, `$0F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
