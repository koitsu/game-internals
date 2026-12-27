# Dokuganryuu Masamune (J)

Dokuganryuu Masamune (Japan).nes

- MD5: ceab2855e540de8370a9b993dc99ed68
- SHA1: 380702c15f5e80c28031b12206e03295422188d7
- SHA256: bff52af669add50a040d06161611d991a95852a821f5f138ab540e26572c280e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $C010, RESET $FF20, IRQ $FF20.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 2 $87B1, bank 3 $8173. Buttons in `$22`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
