# Deep Dungeon IV - Kuro no Youjutsushi (J)

Deep Dungeon IV - Kuro no Youjutsushi (Japan).nes

- MD5: 67a935c58a8d35a68a2801ec954c6e49
- SHA1: 72b99441924d2935133778baccc708b0b5343e59
- SHA256: 9149de135203e059fb95ff8bed8bfb025727712517151e53ff17616ccee083c5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $FEEA, RESET $FE80, IRQ $FF8B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C857. Buttons in `$F5`, `$00`, `$01`, `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
