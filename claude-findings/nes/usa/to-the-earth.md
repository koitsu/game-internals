# To the Earth (U)

To the Earth (USA).nes

- MD5: 5fbbaf1c09d90c77cff9021f439832f5
- SHA1: 7ee7f246a7b504f7260b6cffbfc60cf223588a75
- SHA256: 37416a44d47965712071bae217905312c8543513a1123385ba6c14f10b24ec26

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 2x16K PRG, 4x8K CHR. NMI $E306, RESET $E144, IRQ $9EC1.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $E4CE, bank 1 $E5A8. Buttons in `$00`, `$E1`, `$E2`, `$04`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
