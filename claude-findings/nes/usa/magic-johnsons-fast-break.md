# Magic Johnson's Fast Break (U)

Magic Johnson's Fast Break (USA).nes

- MD5: 746f494265d5686e00a5ad1fe951202e
- SHA1: d06e17644b4229e52bbb1ac70285bb524d264b05
- SHA256: 204d65472fd2baf0e2cd8b582eb78df832d45623066f9c10286aa69cf6e8967a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 4x16K PRG, 16x8K CHR. NMI $07FD, RESET $FF00, IRQ $FF89.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $C55D, bank 3 $C5CE. Buttons in `$0332`, `$0333`, `$0336`, `$0337`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
