# The Simpsons - Bartman Meets Radioactive Man (U)

Simpsons, The - Bartman Meets Radioactive Man (USA).nes

- MD5: 501f1d8cf5cfce79c896a3bfa4af94aa
- SHA1: 14c7842a2f2a248c424dd5d94869d774b96b4b32
- SHA256: 292a3f90cb91c7472e9bc35a4ebe732ed8a2517d8bb44e4f205441d5ccf84815

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C11B, RESET $FFDB, IRQ $C19D.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C599. Buttons in `$049A`, `$26`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
