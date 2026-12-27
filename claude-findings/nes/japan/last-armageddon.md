# Last Armageddon (J)

Last Armageddon (Japan).nes

- MD5: dd6b17de78f221582ad904cca0dfbfaa
- SHA1: f75ac9d0905c0bd0a7e219b9f4636e4962f8933d
- SHA256: 72935c1c7eac240ac3149c4fd79c634188584233b27218086bdc1e6c1f164d0b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $E705, RESET $E11A, IRQ $EC88.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 31 $EF0A. Buttons in `$70`, `$72`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
