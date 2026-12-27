# Bloody Warriors - Shan-Go no Gyakushuu (J)

Bloody Warriors - Shan-Go no Gyakushuu (Japan).nes

- MD5: 1f572ac47fb1ce4bcab100b341cc5e72
- SHA1: 186b86c0004e43e707f00248dce1a9a2f9818702
- SHA256: 71f9ab0bd73e747b4398b9d707673568f0a2643be2ff4c832423aa6da9840a85

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C000, RESET $FF5C, IRQ $FF5C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C203. Buttons in `$3A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 15 $C027: "KAZZOH"
