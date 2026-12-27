# Tenkaichi Bushi - Keru Naguuru (J)

Tenkaichi Bushi - Keru Naguuru (Japan).nes

- MD5: 48f8ffe105f409f6f8d83c199f94fda7
- SHA1: d8cf617ee52b34fa2b8813b7f84c575b50ea76e6
- SHA256: d2f3daa866ee3b4c64d41480eb9a1e772a0c42ec43c7e860bc4ceaeabe75cb6c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $FC90, RESET $FC00, IRQ $FC00.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FFAC. Buttons in `$10`, `$28`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
