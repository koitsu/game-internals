# Double Dribble (U)

Double Dribble (USA) (Rev 1).nes

- MD5: 1d0af59bea4c9583a9cba8a7c75809d7
- SHA1: 6ac858659f1c2e86998f26705759b32233f83011
- SHA256: 79d5e37a1183dfe9c23dc7d863d23c3723cedc5001b369400121410b5d79c73c

Double Dribble (USA).nes

- MD5: 23b0db1cb0a48d1f5f05d976ec3df6f2
- SHA1: d0f467306af230bfb1332cc39a5d3459b27d2201
- SHA256: 9527721a7a3fdc8fdfb15c49a526f0a7205df1efbf1468e8a8bd10dc787b477e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C036, RESET $C001, IRQ $C08F.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C31F. Buttons in `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C036, RESET $C001, IRQ $C08F.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Double Dribble (USA) (Rev 1).nes`.
