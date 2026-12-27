# Tetris 2 + Bombliss (J)

Tetris 2 + Bombliss (Japan) (Rev 1).nes

- MD5: e00ae4799c8cfce0bc66fa238d7eb1d9
- SHA1: 596a7074a9a53bdeca61276dfe7ead890b448baf
- SHA256: 716bf64b1bff1af957d67283fa770c33212bbd26a59328cb7b2197909921436d

Tetris 2 + Bombliss (Japan).nes

- MD5: 08eb6ebffca40859ffb80f8130e42063
- SHA1: 7d29802903f3eaf94f14c547bcda2d5e4a994c80
- SHA256: 485e2df5729f0a225fd42b9ac56c54fc3806d932d508fd183da96b91c74d9259

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C8E9, RESET $FFD8, IRQ $CF2C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C982, bank 7 $CE98. Buttons in `$14`, `$15`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C8E9, RESET $FFD8, IRQ $CF2C.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Tetris 2 + Bombliss (Japan) (Rev 1).nes`.
