# Pizza Pop! (J)

Pizza Pop! (Japan).nes

- MD5: 9befb3ca6283b47b5edbb4cb4c875455
- SHA1: 76dd18619ca780ca140555c2eb165623b6758bc1
- SHA256: 9e035bcf776b12498bf72046261146febd4f24e01944c1586e05aab9b042bf64

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 18, 8x16K PRG, 16x8K CHR. NMI $CAA1, RESET $FE3F, IRQ $CD03.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CC60. Buttons in `$10`, `$24`, `$25`, `$36`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
