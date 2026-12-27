# Lupin Sansei - Pandora no Isan (J)

Lupin Sansei - Pandora no Isan (Japan).nes

- MD5: 7df229fd06eb8359a1d1d8aa666cf027
- SHA1: 9fd37ad1b34bf0ad3e69e2f72b1244924f1d5a6e
- SHA256: bbedc7b8735c8cdbb6f313011df7ca87d520dcedd21a252131641cf4bf77171a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $ED4E, RESET $C000, IRQ $EE07.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C4BA, bank 7 $FE11. Buttons in `$1C`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
