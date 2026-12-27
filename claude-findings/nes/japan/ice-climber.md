# Ice Climber (J)

Ice Climber (Japan) (En).nes

- MD5: 29b3b4e35e3a574d5f9b7c990459a849
- SHA1: 32e64e4a3bea348d77dd284d2d48bf48f65ab427
- SHA256: 1fc465974e901e41cf7d260b74844cc3345a44904ff9722a1f5aced44cacc44a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C076, RESET $C014, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $CB03. Buttons in `$70`, `$15`, `$B2`, `$14`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
