# Ushio to Tora - Shinen no Taiyou (J)

Ushio to Tora - Shinen no Taiyou (Japan).nes

- MD5: 6ef40979664615152a527206c9bdb351
- SHA1: 758a59397034d286badabb283770d1eafd56a3f4
- SHA256: ade58b4d9c392e575e040794f0eccc2615fe98f7f4e6c124b6ca18d9b041523b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $C006, RESET $FFE0, IRQ $C003.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FEB0. Buttons in `$7F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 1 $A0D5: "pixel"
