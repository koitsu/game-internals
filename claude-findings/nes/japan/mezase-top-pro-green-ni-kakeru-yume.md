# Mezase! Top Pro - Green ni Kakeru Yume (J)

Mezase! Top Pro - Green ni Kakeru Yume (Japan).nes

- MD5: ace2e5961a3b7c0b64c828f5315b4ac9
- SHA1: f33a59b1f515d9dfeafb7c8428e1d59de6876627
- SHA256: 69a16e9406a1b315af5ea4c77afdbeab95245bd0bb650d233f02a2db28cbbff9

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 18, 16x16K PRG, 16x8K CHR. NMI $F800, RESET $FDA0, IRQ $FECA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 12 $88A5, bank 15 $F8E2. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 15 $F548: "SAILOR VENUS"
