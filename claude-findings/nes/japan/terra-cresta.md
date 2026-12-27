# Terra Cresta (J)

Terra Cresta (Japan).nes

- MD5: e265aee6218f2ad24bb195b5d8919f17
- SHA1: 76cefe4898bded04f419718ca7fc6cd2f04f84a3
- SHA256: 3f9d83e682cf3f939d561cd31894013d7659229ebe5047ce46f766bd7aa83070

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C70A, RESET $C494, IRQ $C494.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D707. Buttons in `$1C`, `$18`, `$1E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
