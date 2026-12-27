# Moero!! Junior Basket - Two on Two (J)

Moero!! Junior Basket - Two on Two (Japan).nes

- MD5: 199614724452ac0365374a4908293003
- SHA1: daa1799a41bb3e31a9c8dbd1e37095cd3ae3fe68
- SHA256: 595c2b932e1bf7945d2052314db7d3babf0ef868e16d65c1163d1176b363a37d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 75, 8x16K PRG, 16x8K CHR. NMI $E13C, RESET $FFD0, IRQ $E17D.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E18A. Buttons in `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
