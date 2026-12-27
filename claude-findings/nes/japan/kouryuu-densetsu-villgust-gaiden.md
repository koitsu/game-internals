# Kouryuu Densetsu Villgust Gaiden (J)

Kouryuu Densetsu Villgust Gaiden (Japan).nes

- MD5: 111179878dfe348610d5515fba2d5371
- SHA1: 3dadaea8e1097cff5e5fc1c0865764abbf0a43db
- SHA256: 70ad9a71367ac575adac60781c15d6950812cb64fb776522091a5a7533e60c26

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $F6A2, RESET $FF50, IRQ $F71B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $EC94. Buttons in `$25`, `$24`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
