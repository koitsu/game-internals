# Urusei Yatsura - Lum no Wedding Bell (J)

Urusei Yatsura - Lum no Wedding Bell (Japan).nes

- MD5: bd3a773a99993563df93b1df357cddb0
- SHA1: 811eea6dfac344557f65f3adbb5f8d57d5691be5
- SHA256: ac85b4ddfa5f7aa003123d557231cdc8a520fdb51c2bd2d78024903b00e1fecb

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 87, 2x16K PRG, 4x8K CHR. NMI $81C9, RESET $8000, IRQ $8375.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $E4EE. Buttons in `$01`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
