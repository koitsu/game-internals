# Tsuppari Oozumou (J)

Tsuppari Oozumou (Japan).nes

- MD5: 8203754c9e1844deca3445003784e5ab
- SHA1: 185bc5fb11c65db3d1f5d4c9cce5b0388cb4bd92
- SHA256: 98ed9d4dc17b33d9d3d193ae632dceadce811f1d0112950663271da13f124e57

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8050, RESET $8000, IRQ $8050.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80F2. Buttons in `$0304`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
