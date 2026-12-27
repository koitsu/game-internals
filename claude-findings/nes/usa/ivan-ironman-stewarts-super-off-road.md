# Ivan 'Ironman' Stewart's Super Off Road (U)

Ivan 'Ironman' Stewart's Super Off Road (USA).nes

- MD5: fe75ef763c4d1e1a3e730defb75d3bef
- SHA1: fd7d5561a88f69c900c3fd71a95bcdba4296a11a
- SHA256: 1636e406f8cb96a7d8fb64277165b257768bed8eabbfb2559a3f8a1aa52ec306

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FFEC, RESET $FFE4, IRQ $FFBD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E882. Buttons in `$26`, `$28`, `$07F5`, `$07F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
