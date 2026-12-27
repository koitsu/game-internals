# Wagyan Land 2 (J)

Wagyan Land 2 (Japan).nes

- MD5: 7215636fd56c1e3ef8e65bf0de1a7a2e
- SHA1: 201d0c2a99ecffb438ea8ab49422db7cf3ab1c3f
- SHA256: 55fd42bcf88149870b9b7e71496c3814c0338210b362152539a112cd7c1087c8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 210, 16x16K PRG, 16x8K CHR. NMI $FA25, RESET $F9B5, IRQ $FB6E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $FCF6. Buttons in `$06`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
