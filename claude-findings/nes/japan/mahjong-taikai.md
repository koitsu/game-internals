# Mahjong Taikai (J)

Mahjong Taikai (Japan).nes

- MD5: 6a619ceb31985bddae2f1fe6f018c776
- SHA1: 899e85df933ee2d9764b77aaabc3af0bd4da42d9
- SHA256: 0d095920c47ed3b743ea5354d460e6a83de4aaf1d4ca0b9f0c9c24d14beea80e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $DA0F, RESET $F621, IRQ $F530.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F551. Buttons in `$F9`, `$FA`, `$FB`, `$FC`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
