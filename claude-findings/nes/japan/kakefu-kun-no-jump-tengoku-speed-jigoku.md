# Kakefu-kun no Jump Tengoku - Speed Jigoku (J)

Kakefu-kun no Jump Tengoku - Speed Jigoku (Japan).nes

- MD5: f54385b856ef353f3fa6de978940b821
- SHA1: 9fe3e158759db6b3f6fef4e1266b4adc9c126099
- SHA256: 43aa48467fe613ad3a8584b1940f5aaaab66486e7152b66382964313a4583244

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C154, RESET $C000, IRQ $C154.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 2 $89C4, bank 3 $849D. Buttons in `$052F`, `$C9`, `$C7`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
