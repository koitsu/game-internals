# Garfield no Isshukan (J)

Garfield no Isshukan (Japan) (En).nes

- MD5: 58ae3379c06a85e47f1f8e347b086a19
- SHA1: 8ec3c42e0b788eb7f3e1b1d0e6b3495a6a92a05d
- SHA256: 682c6d255760c8379eb42345623e19da55e5bce39cdc06aded620cd12e3eeb5f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C063, RESET $C000, IRQ $8080.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 4 $A185. Buttons in `$3B`, `$3C`, `$3F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
