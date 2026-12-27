# Infiltrator (U)

Infiltrator (USA).nes

- MD5: aff008665bbfb28bb1241fc7f8d6b63c
- SHA1: 26b481b98f8b8bc593c8954b596c7c82c65384d5
- SHA256: aa33eeb51c3a9d34d97fb95047a3102130059f0bd31d7354f72b416089b955d8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F6A5, RESET $F70D, IRQ $F6F6.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F7E5. Buttons in `$00`, `$09`, `$0A`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
