# Esper Bouken Tai (J)

Esper Bouken Tai (Japan).nes

- MD5: e84686675ea47eae7172fe7ec05c54ca
- SHA1: 85c07547156833b08d23765f7fb3ba3ca16df0df
- SHA256: 09bfc36da45e094878f45386aa1d72c3a414e516eb8f7304dd4125af8478996b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 16x16K PRG, no CHR ROM. NMI $FFBC, RESET $C684, IRQ $FFF9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $F601. Buttons in `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
