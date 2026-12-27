# Darkman (U)

Darkman (USA).nes

- MD5: ee9f02bf357289206f3705f64f6eb5c1
- SHA1: 04dd75a182571adf7ef5290d883e917441b428f5
- SHA256: b83515428466c4d95a44027e53061f211273ab0e43722b617c43987c9629ecba

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F5DC, RESET $FF60, IRQ $F633.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C0C0, bank 7 $F63E. Buttons in `$18`, `$19`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 0 $8F46: "derma H 8"
