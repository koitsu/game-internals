# Zoids - Chuuou Tairiku no Tatakai (J)

Zoids - Chuuou Tairiku no Tatakai (Japan) (Rev 1).nes

- MD5: a68fdf4910ce689ab358004834b2fa6c
- SHA1: 7bfec9158e1e45bb343d01cdcd211998d075b903
- SHA256: 141e75aa110476695745c516b8b7c4040b270c4ff10557f98d5a5f4cc01080a0

Zoids - Chuuou Tairiku no Tatakai (Japan).nes

- MD5: 0cb6d8a926e84f20290851974585e46a
- SHA1: 781d44ebdee0b2428f2bbd8c1e52c609efca1fba
- SHA256: 2bc33775d37ba4c83fbd9eedc6747972b0f43da196a43c35f767d7e669dd8f18

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C079, RESET $C008, IRQ $61E3.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C23F. Buttons in `$4E`, `$36`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C079, RESET $C008, IRQ $61E3.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Zoids - Chuuou Tairiku no Tatakai (Japan) (Rev 1).nes`.
