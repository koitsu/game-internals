# Hokuto no Ken 3 - Shin Seiki Souzou Seiken Retsuden (J)

Hokuto no Ken 3 - Shin Seiki Souzou Seiken Retsuden (Japan).nes

- MD5: b6114a1e3a64336024caadf097a03ee7
- SHA1: 6b7da5b3a123f1293d20fc42866ad5884cdc2d02
- SHA256: 10e77786243fea6265988930b7ea3f75b8e0640b06ba0c837520555b2ca532a0

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C883, RESET $FFF0, IRQ $C9B2.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $AE8F. Buttons in `$05`, `$03`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
