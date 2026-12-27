# Perman Part 2 - Himitsu Kessha Madoodan o Taose! (J)

Perman Part 2 - Himitsu Kessha Madoodan o Taose! (Japan).nes

- MD5: 812688ce18e5b583bddafbf85bbd83f5
- SHA1: 6f5439c737c641ee682f0d6b68aa021727dca8a9
- SHA256: 82cba7722aafbdb147c7722c36a393e39fe791d05c8b6d6b7ca04af71811d4c4

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 32, 16x16K PRG, 16x8K CHR. NMI $FD00, RESET $FF00, IRQ $FEF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 14 $AB62. Buttons in `$9F`, `$0D`, `$9E`, `$1B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
