# Battle Rush - Build Up Robot Tournament (J)

Battle Rush - Build Up Robot Tournament (Japan) (Datach).nes

- MD5: c5603ef04b2644666d3b7db980073be1
- SHA1: 4195c94d413166189eda207c405c8085a6e35ab4
- SHA256: 526faccfe5aefc87fc2d9e70c91c8f53573670ac8ed2b14700a4ea5f1354b829

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 157, 16x16K PRG, no CHR ROM. NMI $E096, RESET $C001, IRQ $E32F.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $E754. Buttons in `$41`, `$40`, `$43`, `$44`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
