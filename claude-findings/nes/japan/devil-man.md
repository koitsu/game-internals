# Devil Man (J)

Devil Man (Japan).nes

- MD5: 40eb9ae726ff0603aeb7d93aadede66f
- SHA1: e5ef673229f8827143c9d46585073022259ca848
- SHA256: b81f3a2ebf5c7452aec4d75153752586f5741fcd994c9cc1d17c96fc0335d852

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 154, 8x16K PRG, 16x8K CHR. NMI $C0B1, RESET $C001, IRQ $C001.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C60C. Buttons in `$0A`, `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
