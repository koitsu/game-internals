# Jeopardy! (U)

Jeopardy! (USA) (Rev 1).nes

- MD5: 1f8e45933144a6e258faf689e276ac71
- SHA1: 88dcee4a1fbc31ede1b3208de89e115a6acdc97b
- SHA256: 7bb325ada2e65455cc001e5019fdf0646f19035ab37ea6d8d7544cee469de38f

Jeopardy! (USA).nes

- MD5: a5148216874adfbe239b9233a0c9abd8
- SHA1: 40df1eb31448ef065ca517acf8c004f38d1e6dba
- SHA256: b1f96523eeb52ff53bc8cc66e4c4c8344acd8799d8d3b178d4ec3f482473c3c5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FEAB, RESET $FF94, IRQ $FEBA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8F78. Buttons in `$1A`, `$19`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 7, 8x16K PRG, no CHR ROM. NMI $FE6F, RESET $FF94, IRQ $FE7E.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Jeopardy! (USA) (Rev 1).nes`.
