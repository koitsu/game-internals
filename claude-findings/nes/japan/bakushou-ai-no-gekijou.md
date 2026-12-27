# Bakushou!! Ai no Gekijou (J)

Bakushou!! Ai no Gekijou (Japan).nes

- MD5: 0bd03ab891e28cef28b66cdd7dbc731b
- SHA1: a342e6767d5f29e4533acfdd0ac0431b5185b00b
- SHA256: 0b55ca83c653668156de773b7b6ab5087ed70f218156cee0cd79dbc2100fb51c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FD44, RESET $FC9D, IRQ $FF8D.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FE8B, bank 7 $FEFB. Buttons in `$28`, `$2C`, `$2B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
