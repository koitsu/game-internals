# Hikari no Senshi Foton - The Ultimate Game on Planet Earth (J)

Hikari no Senshi Foton - The Ultimate Game on Planet Earth (Japan).nes

- MD5: a7a44d94be46a1430b34165355b5b36c
- SHA1: 6e3ed8313de387c5c5b8820e1714da0056536e2f
- SHA256: a0ee3be24df4ec9316637ec4a8c5a8629c59bd33e07b6ccff31d656522514c70

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $CD56, RESET $C008, IRQ $CDC4.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F08D. Buttons in `$02D0`, `$02D1`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
