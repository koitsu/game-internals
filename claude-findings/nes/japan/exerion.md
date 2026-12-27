# Exerion (J)

Exerion (Japan) (En).nes

- MD5: f0e7698aad182f7b2d612c767e77b445
- SHA1: 0ed823e7f4c0cc9e9e8a0566a7e13cf57a6f7902
- SHA256: e0ee59638fb7242bf2bc9750e17110ba58e39b75feef4c040827df670eb1ec15

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $84EA, RESET $8000, IRQ $85AD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C669. Buttons in `$F0`, `$F2`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
