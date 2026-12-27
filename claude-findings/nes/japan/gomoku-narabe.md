# Gomoku Narabe (J)

Gomoku Narabe (Japan).nes

- MD5: 7d7d0b4566ab46a0e8aae0a7f61f58f0
- SHA1: 96511c042a17d7dfe953992a3aeb1b3090053c87
- SHA256: 198189e8d000fd1c80c4cade4e784e1234144c73e72e60775fc3300242c86073

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C777, RESET $C700, IRQ $C809.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C852. Buttons in `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
