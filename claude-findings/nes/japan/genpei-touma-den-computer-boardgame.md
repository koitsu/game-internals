# Genpei Touma Den - Computer Boardgame (J)

Genpei Touma Den - Computer Boardgame (Japan).nes

- MD5: 6db3bf7f7a2a4bf2e3a7282f30412118
- SHA1: 40e035046db052af6f2c176ea7a0a99c6e20123f
- SHA256: f361a593f0cab08d365ae48c3884d97217b93c0b9f068fe277b32e54f2d66d61

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $C4B4, RESET $C020, IRQ $C020.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C24C. Buttons in `$2D`, `$0320`, `$0321`, `$22`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
