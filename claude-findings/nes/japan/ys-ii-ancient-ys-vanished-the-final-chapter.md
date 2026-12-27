# Ys II - Ancient Ys Vanished - The Final Chapter (J)

Ys II - Ancient Ys Vanished - The Final Chapter (Japan).nes

- MD5: d049522a58edd921c1488c6f95a814ec
- SHA1: 2e9393de9cd684f556c0348d8728bdf9a86c1f95
- SHA256: 03308cad98f62347f9dec8bdcce386f04e8f62275beb83682eb8880b7c2f69c3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $CB56, RESET $FF10, IRQ $EFCC.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $E3C7. Buttons in `$0496`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
