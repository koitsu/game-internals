# Honoo no Toukyuuji - Dodge Danpei (J)

Honoo no Toukyuuji - Dodge Danpei (Japan).nes

- MD5: 16413b12c9ea406f4102cab7f5d09a2f
- SHA1: c263ccc83c46f57cf097692f5d92a88377d939c5
- SHA256: df8f6134dcc0789bd0dc2dd478dadf0927f4545647a8dfde22bc9fffe3576586

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 69, 8x16K PRG, 32x8K CHR. NMI $E4AE, RESET $F767, IRQ $E47A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E55D. Buttons in `$6B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
