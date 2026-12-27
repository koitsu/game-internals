# Capcom's Gold Medal Challenge '92 (U)

Capcom's Gold Medal Challenge '92 (USA).nes

- MD5: 601e9b52222addfd0c10da27820e2ec0
- SHA1: e3a4b5a4aa532c12b3232dfc2fe2149d3a4d09d0
- SHA256: baaac253cd4d9e7e4ae3925261c7010f1a5c89ea32667e7d38cda0b684e950f8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C0F8, RESET $FFD8, IRQ $C20F.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C3BC. Buttons in `$89`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $C0CA: "make softwar"
