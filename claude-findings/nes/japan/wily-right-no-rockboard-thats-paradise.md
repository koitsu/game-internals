# Wily & Right no Rockboard - That's Paradise (J)

Wily & Right no Rockboard - That's Paradise (Japan).nes

- MD5: 44c5a3db3e0b2fc04cff34294598928f
- SHA1: fc62a8232b96e098f9175870f7cd0d38068e7770
- SHA256: d36bd983ad8b87103a7298c80ae0aba05acf01220f3a679c85499b22b67785cc

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 16x16K PRG, no CHR ROM. NMI $C009, RESET $FF70, IRQ $C159.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $815B. Buttons in `$89`, `$8A`, `$23`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
