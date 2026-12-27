# Wizardry II - Llylgamyn no Isan (J)

Wizardry II - Llylgamyn no Isan (Japan).nes

- MD5: ae8dea041250898a6a496156f38c94a5
- SHA1: 410e3f31b1f00a39e3ed08d2aa3aafd355aeeb31
- SHA256: 5d1418c3cb73741162eec110667b7c30966eb2134513122d8bf26c4677dce427

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E08E, RESET $E05A, IRQ $E468.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 2 $9056, bank 7 $E34E. Buttons in `$19`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 2 $83FA: "By Kei Cross"
