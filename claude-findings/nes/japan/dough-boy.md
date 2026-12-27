# Dough Boy (J)

Dough Boy (Japan).nes

- MD5: d302894a6a4e738282e77960739f23a0
- SHA1: 4a2be60acf2ee2dd8b4fa8ee3fb617a3fd884913
- SHA256: c3073d092de47cfc4beb4f97d71d5c1a48389687dab6112c51a045260b3007ba

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8066, RESET $8000, IRQ $FD96.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80B8. Buttons in `$09`, `$0A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
